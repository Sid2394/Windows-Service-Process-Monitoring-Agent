from tabulate import tabulate
from colorama import Fore, Style
from system_info import get_system_info
from top_processes import top_cpu_processes


def get_status(cpu, ram, disk):
    """
    Determine system health based on resource usage.
    """

    if cpu < 70 and ram < 70 and disk < 80:
        return Fore.GREEN + "HEALTHY" + Style.RESET_ALL

    elif cpu < 90 and ram < 85 and disk < 90:
        return Fore.YELLOW + "WARNING" + Style.RESET_ALL

    else:
        return Fore.RED + "CRITICAL" + Style.RESET_ALL


def show_dashboard(cpu, memory, disk, processes, services):

    info = get_system_info()

    table = [
        ["CPU Usage", f"{cpu['Usage']} %"],
        ["RAM Usage", f"{memory['Usage']} %"],
        ["Disk Usage", f"{disk['Usage']} %"],
        ["Running Processes", len(processes)],
        ["Running Services", len(services["running"])],
        ["Stopped Services", len(services["stopped"])],
        ["System Status", get_status(
            cpu["Usage"],
            memory["Usage"],
            disk["Usage"]
        )]
    ]

    print("\n")
    print("=" * 75)
    print("         WINDOWS SERVICE & PROCESS MONITORING AGENT")
    print("=" * 75)

    print(f"\nComputer Name : {info['Computer']}")
    print(f"User          : {info['User']}")
    print(f"Operating Sys : {info['OS']}")
    print(f"Processor     : {info['Processor']}")
    print(f"Python        : {info['Python']}")
    print(f"Current Time  : {info['Time']}")

    print()

    print(tabulate(
        table,
        headers=["Parameter", "Value"],
        tablefmt="fancy_grid"
    ))

    print("\n" + "=" * 75)
    print("TOP CPU CONSUMING PROCESSES")
    print("=" * 75)

    top_processes = top_cpu_processes()

    process_table = []

    for process in top_processes:

        process_table.append([
            process["pid"],
            process["name"],
            f"{process['cpu']:.1f}%"
        ])

    print(tabulate(
        process_table,
        headers=["PID", "Process Name", "CPU Usage"],
        tablefmt="grid"
    ))