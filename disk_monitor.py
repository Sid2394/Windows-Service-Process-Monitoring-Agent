import psutil
from config import DISK_THRESHOLD
from alerts import disk_alert
from logger import write_log


def monitor_disk():

    disk = psutil.disk_usage('/')

    disk_percent = disk.percent

    write_log("info", f"Disk Usage : {disk_percent}%")

    if disk_percent >= DISK_THRESHOLD:
        disk_alert(disk_percent)

    return disk


def disk_details():

    disk = psutil.disk_usage('/')

    return {
        "Total": round(disk.total / (1024**3), 2),
        "Used": round(disk.used / (1024**3), 2),
        "Free": round(disk.free / (1024**3), 2),
        "Usage": disk.percent
    }