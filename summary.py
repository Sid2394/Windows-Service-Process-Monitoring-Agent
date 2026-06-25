from datetime import datetime

start_time = datetime.now()

cpu_alerts = 0
memory_alerts = 0
disk_alerts = 0
blacklist_alerts = 0


def increase_cpu():
    global cpu_alerts
    cpu_alerts += 1


def increase_memory():
    global memory_alerts
    memory_alerts += 1


def increase_disk():
    global disk_alerts
    disk_alerts += 1


def increase_blacklist():
    global blacklist_alerts
    blacklist_alerts += 1


def show_summary(processes, services):

    duration = datetime.now() - start_time

    print("\n")
    print("=" * 60)
    print("               MONITORING SUMMARY")
    print("=" * 60)

    print(f"Monitoring Duration : {duration}")
    print()

    print(f"CPU Alerts          : {cpu_alerts}")
    print(f"Memory Alerts       : {memory_alerts}")
    print(f"Disk Alerts         : {disk_alerts}")
    print(f"Blacklisted Alerts  : {blacklist_alerts}")
    print()

    print(f"Running Processes   : {processes}")
    print(f"Running Services    : {services}")
    print()

    print("Log File            : monitor.log")
    print("CSV File            : monitor.csv")

    print("=" * 60)