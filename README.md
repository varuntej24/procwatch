# ProcWatch

(Rename if you picked another name.)

Read-only process monitoring tool built with Python.

## Features
TODO - fill in on Day 6

## Install and run
```
python -m venv venv
pip install -r requirements.txt
python main.py
```

## Tests
```
python -m unittest discover -s tests -t . -v
```

## Limitations
- Uses polling, so very short-lived processes can be missed
- Alerts are heuristics, not proof of malware
- Read-only: never kills or changes processes
