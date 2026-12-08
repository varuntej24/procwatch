def print_process_table(processes, limit=30):
    ordered = sorted(processes, key=lambda p: p.memory_mb, reverse=True)

    print(f"\n{'PID':<8}{'NAME':<30}{'USER':<25}{'MEMORY (MB)':>12}")
    print("-" * 75)

    for p in ordered[:limit]:
        print(f"{p.pid:<8}{p.name[:28]:<30}{p.username[:23]:<25}{p.memory_mb:>12.1f}")

    shown = min(limit, len(ordered))
    print(f"\nShowing top {shown} of {len(ordered)} processes (by memory)")