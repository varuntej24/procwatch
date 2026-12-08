import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2}
SHELLS = ["powershell.exe", "pwsh.exe"]


def load_config():
    for filename in ["config.json", "config.example.json"]:
        path = os.path.join(BASE_DIR, filename)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    return {}


def make_alert(severity, rule, reason, proc):
    return {
        "severity": severity,
        "rule": rule,
        "reason": reason,
        "pid": proc.pid,
        "name": proc.name,
        "exe": proc.exe,
    }


def check_suspicious_folder(proc, config):
    exe = proc.exe.lower()
    for trusted in config.get("trusted_paths", []):
        if trusted.lower() in exe:
            return None
    for folder in config.get("suspicious_folders", []):
        if f"\\{folder}\\" in exe:
            return make_alert("low", "suspicious_folder",
                              f"Runs from a '{folder}' folder", proc)
    return None


def check_cmdline(proc, config):
    if proc.name.lower() not in SHELLS:
        return None
    cmdline = proc.cmdline.lower()
    for pattern in config.get("suspicious_cmdline_patterns", []):
        if pattern in cmdline:
            return make_alert("high", "suspicious_cmdline",
                              f"Command line contains '{pattern}'", proc)
    return None


def check_masquerading(proc, config):
    expected = config.get("protected_names", {}).get(proc.name.lower())
    if expected and proc.exe and not proc.exe.lower().startswith(expected.lower()):
        return make_alert("high", "masquerading",
                          f"{proc.name} should run from {expected}", proc)
    return None


RULES = [check_suspicious_folder, check_cmdline, check_masquerading]


def scan_processes(processes, config=None):
    if config is None:
        config = load_config()
    alerts = []
    for proc in processes:
        for rule in RULES:
            alert = rule(proc, config)
            if alert:
                alerts.append(alert)
    alerts.sort(key=lambda a: SEVERITY_ORDER[a["severity"]])
    return alerts