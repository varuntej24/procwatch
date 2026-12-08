from dataclasses import dataclass

import psutil


@dataclass
class ProcessInfo:
    pid: int
    ppid: int
    name: str
    username: str
    exe: str
    cmdline: str
    cpu: float
    memory_mb: float
    create_time: float


def get_all_processes():
    processes = []
    attrs = ["pid", "ppid", "name", "username", "exe",
             "cmdline", "cpu_percent", "memory_info", "create_time"]

    for proc in psutil.process_iter(attrs):
        try:
            info = proc.info
            memory = info["memory_info"]
            memory_mb = memory.rss / (1024 * 1024) if memory else 0.0

            process = ProcessInfo(
                pid=info["pid"],
                ppid=info["ppid"] or 0,
                name=info["name"] or "unknown",
                username=info["username"] or "unknown",
                exe=info["exe"] or "",
                cmdline=" ".join(info["cmdline"] or []),
                cpu=info["cpu_percent"] or 0.0,
                memory_mb=memory_mb,
                create_time=info["create_time"] or 0.0,
            )
            processes.append(process)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes