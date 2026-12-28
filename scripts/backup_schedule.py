"""Run the database backup once per UTC day in the existing web container."""

import subprocess
import sys
from datetime import datetime, time, timedelta, timezone
from pathlib import Path
from time import sleep


def main():
    scripts = Path(__file__).resolve().parent
    command = [
        sys.executable, str(scripts / 'database_transfer.py'), 'daily',
        '--certificate', str(scripts / 'backup-recipient.pem'),
    ]
    while True:
        if subprocess.run(command, check=False).returncode:
            sleep(15 * 60)
            continue
        now = datetime.now(timezone.utc)
        next_backup = datetime.combine(now.date() + timedelta(days=1), time(3), timezone.utc)
        sleep((next_backup - now).total_seconds())


if __name__ == '__main__':
    main()
