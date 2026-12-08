from core.monitor import monitor, show_recent_events
from core.process_reader import get_all_processes
from core.system_stats import get_system_stats
from core.tree import print_tree
from detection.rules import scan_processes
from storage.logger import log_record
from utils.formatting import print_alerts, print_process_table, print_system_stats


def show_menu():
    print("\n=== ProcWatch ===")
    print("1. All processes")
    print("2. Real-time monitoring")
    print("3. Process tree")
    print("4. System resource usage")
    print("5. Security alerts")
    print("6. Recent process events")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ")
        if choice == "7":
            print("Goodbye!")
            break
        elif choice == "1":
            processes = get_all_processes()
            print_process_table(processes)
        elif choice == "2":
            monitor()
        elif choice == "3":
            processes = get_all_processes()
            print_tree(processes)
        elif choice == "4":
            stats = get_system_stats()
            print_system_stats(stats)
        elif choice == "5":
            processes = get_all_processes()
            alerts = scan_processes(processes)
            print_alerts(alerts)
            for alert in alerts:
                log_record("alert", alert)
        elif choice == "6":
            show_recent_events()
        else:
            print("Invalid choice. Please type a number from 1 to 7.")


if __name__ == "__main__":
    main()