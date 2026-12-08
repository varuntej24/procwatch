def print_process_table(processes, limit=30):
    ordered = sorted(processes, key=lambda p: p.memory_mb, reverse=True)

    print(f"\n{'PID':<8}{'NAME':<30}{'USER':<25}{'MEMORY (MB)':>12}")
    print("-" * 75)

    for p in ordered[:limit]:
        print(f"{p.pid:<8}{p.name[:28]:<30}{p.username[:23]:<25}{p.memory_mb:>12.1f}")

    shown = min(limit, len(ordered))
    print(f"\nShowing top {shown} of {len(ordered)} processes (by memory)")


def print_system_stats(stats):
    print("\n--- System Resource Usage ---")
    print(f"CPU:  {stats['cpu_percent']:.1f}%")
    print(f"RAM:  {stats['ram_used_gb']:.1f} / {stats['ram_total_gb']:.1f} GB ({stats['ram_percent']:.1f}%)")
    print(f"Disk: {stats['disk_used_gb']:.1f} / {stats['disk_total_gb']:.1f} GB ({stats['disk_percent']:.1f}%)")


def print_alerts(alerts):
    print("\n--- Security Alerts ---")
    if not alerts:
        print("No alerts. Nothing suspicious found.")
        return
    for a in alerts:
        print(f"[{a['severity'].upper():<6}] {a['name']} (PID {a['pid']}): {a['reason']}")
        if a["exe"]:
            print(f"         {a['exe']}")
    print(f"\n{len(alerts)} alert(s). Alerts are hints, not proof of malware.")