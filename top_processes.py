import psutil
import time

from config import SHOW_TOP_PROCESSES

def top_cpu_processes(limit=SHOW_TOP_PROCESSES):
    """
    Returns the top CPU-consuming processes.
    """

    # First sample
    for process in psutil.process_iter():
        try:
            process.cpu_percent(None)
        except Exception:
            pass

    # Wait a moment for accurate CPU calculation
    time.sleep(0.5)

    process_list = []

    for process in psutil.process_iter(['pid', 'name']):

        try:

            cpu = process.cpu_percent(None)

            process_list.append({
                "pid": process.info["pid"],
                "name": process.info["name"],
                "cpu": cpu
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            pass

    process_list.sort(key=lambda x: x["cpu"], reverse=True)

    return process_list[:limit]