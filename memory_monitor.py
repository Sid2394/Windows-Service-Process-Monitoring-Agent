import psutil
from config import MEMORY_THRESHOLD
from alerts import memory_alert
from logger import write_log


def monitor_memory():

    memory = psutil.virtual_memory()

    memory_percent = memory.percent

    write_log("info", f"Memory Usage : {memory_percent}%")

    if memory_percent >= MEMORY_THRESHOLD:
        memory_alert(memory_percent)

    return memory


def memory_details():

    memory = psutil.virtual_memory()

    return {
        "Total": round(memory.total / (1024**3), 2),
        "Available": round(memory.available / (1024**3), 2),
        "Used": round(memory.used / (1024**3), 2),
        "Usage": memory.percent
    }