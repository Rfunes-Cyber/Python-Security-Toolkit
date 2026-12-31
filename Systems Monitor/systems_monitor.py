import psutil # Imported libraries
import os

def get_system_info(): # Get System Information
    computer_info = {
        "CPU": psutil.cpu_percent(interval=1),
        "RAM": psutil.virtual_memory(),
        "DISK": psutil.disk_usage(os.path.abspath(os.sep)),
    }
    return computer_info

def format_bytes(byte_count):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if byte_count < 1024.0:
            return f"{byte_count:.2f} {unit}"
        byte_count /= 1024.0
    return f"{byte_count:.2f} PB"

def display_results(computer_info, top_5): # Display Results
    cpu = computer_info.get("CPU")
    ram = computer_info.get("RAM")
    disk = computer_info.get("DISK")

    print(" " * 13 + "---System Monitor---\n")
    print(f"{'Resource':<12}{'Used':<12}{'Total':<12}{'Usage':>8}")
    print("-" * 46)

    print(f"{'CPU':<12} {'-':<12} {'-':<12} {f'{cpu}%':>8}")
    print(f"{'RAM':<12} {format_bytes(ram.used):<12} {format_bytes(ram.total):<12} {f'{ram.percent}%':>8}")
    print(f"{'Disk':<12} {format_bytes(disk.used):<12} {format_bytes(disk.total):<12} {f'{disk.percent}%':>8}")
    print()
    print(f"{'PID':<15} {'Process Name':<15} {'Memory %':>7}")
    print("-" * 46)
    for proc in top_5:
        print(f"{proc['pid']:<15} {proc['name']:<15} {proc['memory_percent']:<9.2f}%")
    print()

def get_running_processes(): 
    process_info = []

    for process in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try: 
            info = process.info
            if info['memory_percent'] is not None:
                process_info.append(info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    top_5 = sorted(process_info, key=lambda p: p['memory_percent'], reverse=True)[:5]
    return top_5


def main(): # Coordinate Everything
    while True:
        print("Accessing your systems information...\n")
        system_info = get_system_info()
        process_info = get_running_processes()

        if system_info:
            display_results(system_info, process_info)

        replay = input("Would you like to test your system again? (yes/no): ")
        if replay.lower().strip() != "yes":
            print("Thank you for checking!")
            break

if __name__ == "__main__":
    main()