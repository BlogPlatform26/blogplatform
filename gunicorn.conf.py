import os
import signal
import subprocess
import sys
from pathlib import Path


def when_ready(server):
    if os.environ.get('BACKUP_SCHEDULE_ENABLED') != '1':
        return
    scheduler = Path(__file__).resolve().parent / 'scripts' / 'backup_schedule.py'
    try:
        server.database_backup_scheduler = subprocess.Popen(
            [sys.executable, str(scheduler)], start_new_session=True,
        )
    except OSError:
        server.log.exception('Could not start the database backup scheduler')


def on_exit(server):
    scheduler = getattr(server, 'database_backup_scheduler', None)
    if scheduler is None or scheduler.poll() is not None:
        return
    try:
        os.killpg(scheduler.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
