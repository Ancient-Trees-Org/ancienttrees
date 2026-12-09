"""The digest's backup light names the missing setup only when the run raised
that error, never for another failure whose log prints the workflow script
(2026-12-09: a Supabase pooler timeout showed as "Hidde's one-time setup").

python3 scripts/test_backup_cell.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from quality import backup_secrets_missing  # noqa: E402

SCRIPT_ECHO = ('backup\tUNKNOWN STEP\t2026-12-08T14:51:58.0047962Z ^[[36;1m  echo '
               '"::error::SUPABASE_DB_URL or BACKUP_PASSPHRASE is not set (BACKUP_RESTORE.md, setup)"^[[0m')
TIMEOUT = ('backup\tUNKNOWN STEP\t2026-12-08T14:52:11.7923346Z ##[error]Process completed with exit code 1.')
RAISED = ('backup\tUNKNOWN STEP\t2026-11-20T10:00:00.0000000Z ##[error]SUPABASE_DB_URL or '
          'BACKUP_PASSPHRASE is not set (BACKUP_RESTORE.md, setup)')


def main():
    assert not backup_secrets_missing(SCRIPT_ECHO + "\n" + TIMEOUT), "timeout read as missing setup"
    assert backup_secrets_missing(SCRIPT_ECHO + "\n" + RAISED), "missing setup not seen"
    assert not backup_secrets_missing(""), "empty log"
    print("ok")


if __name__ == "__main__":
    main()
