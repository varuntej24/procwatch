# ProcWatch

A read-only Windows process monitoring tool written in Python. It lists running processes, shows a parent-child process tree, watches for processes starting and stopping in real time, flags suspicious activity with configurable rules, and logs everything as JSON.

ProcWatch never kills, modifies or injects into any process. It only reads.

## Features

- **Process list**: top processes by memory with PID, name, user and memory use
- **Real-time monitoring**: detects started and terminated processes by comparing snapshots every 2 seconds
- **Process tree**: shows which process started which, as an indented tree
- **System usage**: CPU, RAM and disk usage
- **Security alerts**: rule-based detection with severity levels (low, medium, high)
- **Recent events**: the last 100 process events
- **JSON logging**: events and alerts are written to `logs/procwatch.log`, one JSON object per line

## Screenshots

![Process table](docs/process-table.png)
![Process tree](docs/process-tree.png)
![Security alerts](docs/alerts.png)
![Monitoring](docs/monitoring.png)

## Detection rules

| Rule | Severity | What it checks |
|---|---|---|
| Suspicious folder | low | Program runs from a user-writable folder such as Temp, Downloads or AppData |
| Suspicious command line | high | PowerShell started with flags such as `-enc` or `-windowstyle hidden` |
| Name masquerading | high | A protected system name (for example `svchost.exe`) runs from outside `C:\Windows\System32` |

Rules and lists are loaded from `config.json`. If it does not exist, `config.example.json` is used. To customise them, copy `config.example.json` to `config.json` and edit it. The `trusted_paths` list is there to cut false positives for software you trust.

## Requirements

- Python 3.11 or newer
- Windows 10 or 11 (some rules are Windows-specific; the process list and tree also run on other systems)

## Install and run

```
git clone https://github.com/varuntej24/procwatch.git
cd procwatch
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Run the terminal as Administrator to see details for more system processes.

## Run the tests

```
python -m unittest discover -s tests -t . -v
```

## Project structure

```
procwatch/
  main.py              menu and program entry point
  config.example.json  detection rules and settings
  core/                process_reader, system_stats, tree, monitor
  detection/           rules.py
  storage/             logger.py
  utils/               formatting.py
  tests/               unit tests for rules and the process tree
  docs/                screenshots
```

## Limitations

- It checks for changes by polling every 2 seconds, so very short-lived processes can be missed.
- Alerts are heuristics, not proof of malware. Legitimate software can trigger them.
- Some system processes cannot be read without Administrator rights, and show as "unknown".
- It is a learning project and not a replacement for an antivirus or EDR product.