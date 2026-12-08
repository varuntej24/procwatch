import unittest

from core.process_reader import ProcessInfo
from detection.rules import (check_cmdline, check_masquerading,
                             check_suspicious_folder, scan_processes)

CONFIG = {
    "suspicious_folders": ["appdata", "downloads"],
    "trusted_paths": ["\\appdata\\local\\programs\\microsoft vs code\\"],
    "suspicious_cmdline_patterns": ["-enc", "-windowstyle hidden"],
    "protected_names": {"svchost.exe": "c:\\windows\\system32"},
}


def make_proc(name="test.exe", exe="", cmdline="", pid=100, ppid=1):
    return ProcessInfo(
        pid=pid, ppid=ppid, name=name, username="user", exe=exe,
        cmdline=cmdline, cpu=0.0, memory_mb=10.0, create_time=1.0,
    )


class TestSuspiciousFolder(unittest.TestCase):
    def test_downloads_folder_raises_alert(self):
        proc = make_proc(exe="C:\\Users\\me\\Downloads\\tool.exe")
        alert = check_suspicious_folder(proc, CONFIG)
        self.assertIsNotNone(alert)
        self.assertEqual(alert["severity"], "low")

    def test_normal_folder_is_ignored(self):
        proc = make_proc(exe="C:\\Program Files\\App\\app.exe")
        self.assertIsNone(check_suspicious_folder(proc, CONFIG))

    def test_trusted_path_is_ignored(self):
        proc = make_proc(
            exe="C:\\Users\\me\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")
        self.assertIsNone(check_suspicious_folder(proc, CONFIG))


class TestCmdline(unittest.TestCase):
    def test_encoded_powershell_is_high(self):
        proc = make_proc(name="powershell.exe", cmdline="powershell -enc AAAA")
        alert = check_cmdline(proc, CONFIG)
        self.assertIsNotNone(alert)
        self.assertEqual(alert["severity"], "high")

    def test_non_shell_is_ignored(self):
        proc = make_proc(name="notepad.exe", cmdline="notepad -enc AAAA")
        self.assertIsNone(check_cmdline(proc, CONFIG))


class TestMasquerading(unittest.TestCase):
    def test_svchost_in_wrong_folder_is_high(self):
        proc = make_proc(name="svchost.exe", exe="C:\\Users\\me\\Temp\\svchost.exe")
        alert = check_masquerading(proc, CONFIG)
        self.assertIsNotNone(alert)
        self.assertEqual(alert["severity"], "high")

    def test_svchost_in_system32_is_fine(self):
        proc = make_proc(name="svchost.exe", exe="C:\\Windows\\System32\\svchost.exe")
        self.assertIsNone(check_masquerading(proc, CONFIG))


class TestScan(unittest.TestCase):
    def test_high_alerts_come_first(self):
        low = make_proc(name="a.exe", exe="C:\\Users\\me\\Downloads\\a.exe", pid=1)
        high = make_proc(name="svchost.exe", exe="C:\\Users\\me\\Temp\\svchost.exe", pid=2)
        alerts = scan_processes([low, high], CONFIG)
        self.assertEqual(alerts[0]["severity"], "high")


if __name__ == "__main__":
    unittest.main()