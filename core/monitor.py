import time
from datetime import datetime

from core.process_reader import get_all_processes
from storage.logger import log_record

recent_events = []


def snapshot():
    return {(p.pid, p.create_time): p for p in get_all_processes()}


def add_event(event_type, proc):
    event = {
        "time": datetime.now().strftime("%H:%M:%S"),
        "type": event_type,
        "pid": proc.pid,
        "name": proc.name,
        "exe": proc.exe,
    }
    recent_events.append(event)
    if len(recent_events) > 100:
        recent_events.pop(0)
    log_record("event", event)
    return event


def print_event(event):
    print(f"[{event['time']}] {event['type']:<11} PID {event['pid']:<7} {event['name']}")


def monitor(interval=2):
    print("\nMonitoring started. Press Ctrl+C to stop.\n")
    previous = snapshot()
    try:
        while True:
            time.sleep(interval)
            current = snapshot()
            for key in current.keys() - previous.keys():
                print_event(add_event("STARTED", current[key]))
            for key in previous.keys() - current.keys():
                print_event(add_event("TERMINATED", previous[key]))
            previous = current
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


def show_recent_events():
    print("\n--- Recent Process Events ---")
    if not recent_events:
        print("No events yet. Run option 2 first.")
        return
    for event in recent_events:
        print_event(event)