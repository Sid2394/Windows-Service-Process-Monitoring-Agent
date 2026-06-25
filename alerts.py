"""
alerts.py
Handles all alert generation for the monitoring agent.
"""

from colorama import Fore, Style
from logger import write_log

# Import summary counters
from summary import (
    increase_cpu,
    increase_memory,
    increase_disk,
    increase_blacklist
)


def cpu_alert(cpu):
    """
    Triggered when CPU usage exceeds threshold.
    """
    print(Fore.RED + f"[ALERT] High CPU Usage : {cpu}%")
    print(Style.RESET_ALL)

    increase_cpu()

    write_log(
        "warning",
        f"High CPU Usage : {cpu}%"
    )


def memory_alert(memory):
    """
    Triggered when Memory usage exceeds threshold.
    """
    print(Fore.YELLOW + f"[ALERT] High Memory Usage : {memory}%")
    print(Style.RESET_ALL)

    increase_memory()

    write_log(
        "warning",
        f"High Memory Usage : {memory}%"
    )


def disk_alert(disk):
    """
    Triggered when Disk usage exceeds threshold.
    """
    print(Fore.MAGENTA + f"[ALERT] High Disk Usage : {disk}%")
    print(Style.RESET_ALL)

    increase_disk()

    write_log(
        "warning",
        f"High Disk Usage : {disk}%"
    )


def blacklist_alert(process):
    """
    Triggered when a blacklisted process is detected.
    """
    print(
        Fore.RED +
        f"[SECURITY ALERT] Blacklisted Process Detected : {process}"
    )
    print(Style.RESET_ALL)

    increase_blacklist()

    write_log(
        "critical",
        f"Blacklisted Process : {process}"
    )