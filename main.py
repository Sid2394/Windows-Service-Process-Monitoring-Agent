from service_monitor import monitor_services
from dashboard import show_dashboard
import os
import time

from summary import show_summary

from config import MONITOR_INTERVAL

from datetime import datetime

from cpu_monitor import monitor_cpu, cpu_details
from memory_monitor import monitor_memory, memory_details
from disk_monitor import monitor_disk, disk_details
from process_monitor import monitor_processes


def clear_screen():

    os.system("cls")


try:
    while True:

        clear_screen()

        monitor_cpu()
        monitor_memory()
        monitor_disk()

        cpu = cpu_details()
        memory = memory_details()
        disk = disk_details()

        processes = monitor_processes()
        services = monitor_services()
        print(f"\nLast Refresh : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        
        show_dashboard(
        cpu,
        memory,
        disk,
        processes,
        services
        )

        print("-" * 60)
        print("\nSome Running Services\n")

        for service in services["running"][:15]:
            print(service)

        for process in processes[:20]:
            print(process)

        print("-" * 60)
        print("Refreshing every 2 seconds...\n")

        time.sleep(MONITOR_INTERVAL)

except KeyboardInterrupt:

    print("\nStopping Monitoring Agent...")

    show_summary(
        len(processes),
        len(services["running"])
    )

    print("\nThank you for using Windows Service & Process Monitoring Agent")