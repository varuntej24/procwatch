import os

import psutil


def get_system_stats():
    cpu_percent = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(os.path.abspath(os.sep))

    return {
        "cpu_percent": cpu_percent,
        "ram_used_gb": memory.used / (1024 ** 3),
        "ram_total_gb": memory.total / (1024 ** 3),
        "ram_percent": memory.percent,
        "disk_used_gb": disk.used / (1024 ** 3),
        "disk_total_gb": disk.total / (1024 ** 3),
        "disk_percent": disk.percent,
    }