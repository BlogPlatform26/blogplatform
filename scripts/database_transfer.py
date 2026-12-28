"""Back up PostgreSQL and restore the application schema from App Platform."""

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import boto3
import psycopg
from botocore.exceptions import ClientError
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict, make_conninfo


def db_connection(variable):
    options = conninfo_to_dict(os.environ[variable])
    options.setdefault('sslmode', 'require')
    if options['sslmode'] not in {'require', 'verify-ca', 'verify-full'}:
        raise ValueError('The database connection must require TLS.')
    options['connect_timeout'] = '10'
    return make_conninfo(**options)


def run_tool(command, directory, connection=None):
    env = os.environ.copy()
    if connection:
        options = conninfo_to_dict(connection)
        for key in ('HOST', 'PORT', 'DATABASE', 'USER', 'PASSWORD', 'SSLMODE', 'CONNECT_TIMEOUT'):
            env.pop('PG' + key, None)
        for name, value in options.items():
            setting = 'DATABASE' if name == 'dbname' else name.upper()
            env['PG' + setting] = value
    with (directory / 'tool-errors.log').open('ab') as log:
        process = subprocess.run(command, env=env, stdout=subprocess.PIPE, stderr=log, check=False)
    if process.returncode:
        raise RuntimeError(f'{command[0]} failed with status {process.returncode}.')
    return process.stdout


def archive_database(source, directory, application_only=False):
    archive = directory / 'database.dump'
    scope = ['--schema=public'] if application_only else []
    run_tool(['pg_dump', '-w', '-Fc', *scope, '-f', str(archive)], directory, source)
    toc = run_tool(['pg_restore', '--list', str(archive)], directory).decode()
    run_tool(['pg_restore', '--file', os.devnull, str(archive)], directory)
    if not any('TABLE DATA public django_migrations ' in row for row in toc.splitlines()):
        raise ValueError('The archive does not contain Django migrations data.')
    restore_list = directory / 'restore.list'
    restore_list.write_text('\n'.join(
        row for row in toc.splitlines()
        if not re.match(r'^\d+; \d+ \d+ SCHEMA - public ', row)
    ) + '\n', encoding='utf-8')
    print(f'Archive read verification passed ({archive.stat().st_size:,} bytes).', flush=True)
    return archive, restore_list


def backup_storage():
    region = os.environ.get('SPACES_REGION', 'fra1')
    client = boto3.client(
        's3', region_name=region,
        endpoint_url=os.environ.get('SPACES_ENDPOINT_URL') or f'https://{region}.digitaloceanspaces.com',
        aws_access_key_id=os.environ['SPACES_ACCESS_KEY_ID'],
        aws_secret_access_key=os.environ['SPACES_SECRET_ACCESS_KEY'],
    )
    bucket = os.environ.get('BACKUP_SPACES_BUCKET') or os.environ['SPACES_BUCKET_NAME']
    return client, bucket


def publish_backup(archive, certificate, directory, *, prefix='database-backups/blogplatform', storage=None):
    encrypted = directory / 'database.dump.cms'
    run_tool([
        'openssl', 'cms', '-encrypt', '-binary', '-aes-256-gcm', '-outform', 'DER',
        '-in', str(archive), '-out', str(encrypted), '-recip', str(certificate),
        '-keyopt', 'rsa_padding_mode:oaep', '-keyopt', 'rsa_oaep_md:sha256',
    ], directory)
    client, bucket = storage or backup_storage()
    timestamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    key = f'{prefix}/{timestamp}.dump.cms'
    with encrypted.open('rb') as file:
        digest = hashlib.file_digest(file, 'sha256').hexdigest()
    client.upload_file(str(encrypted), bucket, key, ExtraArgs={
        'ACL': 'private', 'ContentType': 'application/octet-stream', 'Metadata': {'sha256': digest},
    })
    policy = client.get_object_acl(Bucket=bucket, Key=key)
    if any(grant['Grantee']['Type'] != 'CanonicalUser' or grant['Grantee']['ID'] != policy['Owner']['ID']
           for grant in policy['Grants']):
        raise ValueError('The uploaded backup ACL was not private to its owner.')
    body = client.get_object(Bucket=bucket, Key=key)['Body']
    try:
        copied = hashlib.sha256()
        for chunk in body.iter_chunks(chunk_size=1024 * 1024):
            copied.update(chunk)
    finally:
        body.close()
    if copied.hexdigest() != digest:
        raise ValueError('The uploaded backup did not match the encrypted local file.')
    print(f'Encrypted backup uploaded and hash verified: {key}', flush=True)
    return key, digest


def daily_backup(connection, certificate):
    day = datetime.now(timezone.utc).date().isoformat()
    prefix = f'database-backups/blogplatform/daily/{day}'
    marker = f'{prefix}/verified.txt'
    client, bucket = backup_storage()

    # Keep one backup in flight even when DigitalOcean overlaps old and new deployments.
    with psycopg.connect(connection, autocommit=True) as conn:
        locked = conn.execute('SELECT pg_try_advisory_lock(9135, 2837)').fetchone()[0]
        if not locked:
            print('A database backup is already running.', flush=True)
            return 1
        try:
            client.head_object(Bucket=bucket, Key=marker)
        except ClientError as error:
            if error.response['ResponseMetadata']['HTTPStatusCode'] != 404:
                raise
        else:
            print(f'A verified daily database backup already exists for {day}.', flush=True)
            return 0

        with tempfile.TemporaryDirectory(prefix='blogplatform-daily-backup-') as name:
            directory = Path(name)
            archive, _ = archive_database(connection, directory, application_only=True)
            key, digest = publish_backup(archive, certificate, directory, prefix=prefix, storage=(client, bucket))
            client.put_object(
                Bucket=bucket, Key=marker, ACL='private', ContentType='text/plain',
                Body=f'{digest}  {key}\n'.encode('ascii'),
            )
    return 0


def inventory(connection):
    with psycopg.connect(connection) as conn, conn.cursor() as cursor:
        cursor.execute("SET LOCAL TIME ZONE 'UTC'")
        cursor.execute('SET LOCAL extra_float_digits = 3')
        cursor.execute("SELECT tablename FROM pg_tables WHERE schemaname = 'public' ORDER BY tablename")
        tables = {}
        for name, in cursor.fetchall():
            cursor.execute(sql.SQL('''
                SELECT count(*), encode(sha256(convert_to(coalesce(string_agg(digest, '' ORDER BY digest), ''), 'UTF8')), 'hex')
                FROM (SELECT encode(sha256(convert_to(to_jsonb(t)::text, 'UTF8')), 'hex') AS digest
                      FROM {} AS t) AS rows
            ''').format(sql.Identifier('public', name)))
            tables[name] = cursor.fetchone()
        cursor.execute("SELECT sequencename FROM pg_sequences WHERE schemaname = 'public' ORDER BY sequencename")
        sequences = {}
        for name, in cursor.fetchall():
            cursor.execute(sql.SQL('SELECT last_value, is_called FROM {}').format(sql.Identifier('public', name)))
            sequences[name] = cursor.fetchone()
        return tables, sequences


def compare_schema(source, target, directory):
    def schema(connection):
        dump = run_tool(['pg_dump', '-w', '--schema-only', '--schema=public', '--no-owner', '--no-acl'], directory, connection)
        return [
            line for line in dump.splitlines()
            if line.strip()
            and not line.startswith((b'--', b'\\restrict ', b'\\unrestrict '))
            and not re.fullmatch(rb'ALTER TABLE ONLY .* ALTER COLUMN .* SET \(pg_attver=\d+\);', line)
        ]

    if schema(source) != schema(target):
        raise ValueError('The application schema definitions differ after restore.')


def restore(source, target, archive, restore_list, directory, rehearsal):
    with psycopg.connect(target) as conn:
        occupied = conn.execute("SELECT count(*) FROM pg_tables WHERE schemaname = 'public'").fetchone()[0]
        if occupied:
            raise ValueError('The target public schema is not empty.')
        print('Empty target verified.', flush=True)
    options = ['--schema=public', '--no-owner', '--no-acl', '--no-tablespaces', '--use-list', str(restore_list)]
    if rehearsal:
        restore_sql = directory / 'rehearsal.sql'
        run_tool(['pg_restore', *options, '--file', str(restore_sql), str(archive)], directory)
        rolled_back = directory / 'rollback.sql'
        rolled_back.write_text('ROLLBACK;\n', encoding='ascii')
        begun = directory / 'begin.sql'
        begun.write_text('BEGIN;\n', encoding='ascii')
        run_tool(['psql', '-X', '-w', '-v', 'ON_ERROR_STOP=1', '-f', str(begun), '-f', str(restore_sql), '-f', str(rolled_back)], directory, target)
        print('Application restore rehearsal succeeded and the transaction was rolled back.', flush=True)
        return

    before = inventory(source)
    run_tool(['pg_restore', '-w', '--single-transaction', '--exit-on-error', *options,
              '--dbname', conninfo_to_dict(target)['dbname'], str(archive)], directory, target)
    after = inventory(target)
    if before != after or before != inventory(source):
        raise ValueError('Table contents or sequence state differ, or source writes continued.')
    compare_schema(source, target, directory)
    tables, sequences = after
    print(f'Verified {len(tables)} tables, {sum(count for count, _ in tables.values()):,} rows and {len(sequences)} sequences.', flush=True)
    print('Application schema, constraints and indexes match.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['rehearse', 'cutover', 'backup', 'daily'])
    parser.add_argument('--certificate', type=Path)
    parser.add_argument('--application-only', action='store_true', help='Limit scheduled post-cutover backups to the Django schema.')
    args = parser.parse_args()
    if args.mode != 'rehearse' and not args.certificate:
        parser.error('--certificate is required to store an encrypted backup')
    if args.application_only and args.mode != 'backup':
        parser.error('A migration must use a complete source archive')
    os.umask(0o077)
    if args.mode == 'daily':
        try:
            source = db_connection('DATABASE_URL')
            return daily_backup(source, args.certificate)
        except Exception as error:
            print(f'Daily backup stopped: {type(error).__name__}.', flush=True)
            return 1
    source = db_connection('DATABASE_URL')
    target = db_connection('MIGRATION_TARGET_DATABASE_URL') if args.mode != 'backup' else None
    if target:
        fields = ('host', 'port', 'dbname')
        if all(conninfo_to_dict(source).get(field) == conninfo_to_dict(target).get(field) for field in fields):
            parser.error('The source and target connections must be different.')
    directory = Path(tempfile.mkdtemp(prefix='blogplatform-transfer-'))
    try:
        archive, restore_list = archive_database(source, directory, args.application_only)
        if args.certificate:
            publish_backup(archive, args.certificate, directory)
        if target:
            restore(source, target, archive, restore_list, directory, args.mode == 'rehearse')
    except Exception as error:
        # PostgreSQL and SDK errors can include credentials or row values.
        safe = str(error) if type(error) in (ValueError, RuntimeError) else type(error).__name__
        print(f'Transfer stopped: {safe}. Diagnostics are in the private directory {directory}.', flush=True)
        return 1
    shutil.rmtree(directory)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
