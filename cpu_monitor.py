import psutil
from config import CPU_THRESHOLD
from alerts import cpu_alert
from logger import write_log


def monitor_cpu():
    """
    Monitor CPU usage.
    Returns CPU usage percentage.
    """

    cpu_usage = psutil.cpu_percent(interval=1)

    write_log("info", f"CPU Usage : {cpu_usage}%")

    if cpu_usage >= CPU_THRESHOLD:
        cpu_alert(cpu_usage)

    return cpu_usage


def cpu_details():
    """
    Returns CPU information.
    """

    return {
        "Physical Cores": psutil.cpu_count(logical=False),
        "Total Cores": psutil.cpu_count(logical=True),
        "Frequency": round(psutil.cpu_freq().current, 2),
        "Usage": psutil.cpu_percent(interval=1)
    }