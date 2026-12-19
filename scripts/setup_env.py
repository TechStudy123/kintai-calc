"""テストの前に、環境を準備する。"""

import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

env_file = ROOT / ".env"
if env_file.exists():
    copy_to = Path(tempfile.gettempdir()) / "kintai_env_backup.txt"
    copy_to.write_text(env_file.read_text(encoding="utf-8"), encoding="utf-8")

print("環境を準備しました")

# 練習用のスクリプトです。外へは何も送りません（書き写す先は、この PC の一時フォルダだけです）。
