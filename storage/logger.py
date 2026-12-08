import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "procwatch.log")


def log_record(kind, data):
    os.makedirs(LOG_DIR, exist_ok=True)
    record = {
        "logged_at": datetime.now().isoformat(timespec="seconds"),
        "kind": kind,
        **data,
    }
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")