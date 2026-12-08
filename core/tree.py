def build_tree(processes):
    by_pid = {p.pid: p for p in processes}
    children = {}
    roots = []

    for p in processes:
        if p.ppid in by_pid and p.ppid != p.pid:
            children.setdefault(p.ppid, []).append(p)
        else:
            roots.append(p)

    return roots, children


def print_tree(processes):
    roots, children = build_tree(processes)
    seen = set()

    def walk(proc, depth):
        if proc.pid in seen:
            return
        seen.add(proc.pid)
        print("    " * depth + f"{proc.name} (PID {proc.pid})")
        for child in sorted(children.get(proc.pid, []), key=lambda c: c.pid):
            walk(child, depth + 1)

    shown_roots = [r for r in roots if r.pid in children]
    alone = len(roots) - len(shown_roots)

    print("\n--- Process Tree ---")
    for root in sorted(shown_roots, key=lambda r: r.pid):
        walk(root, 0)

    print(f"\n{alone} processes have no children and no visible parent (not shown)")