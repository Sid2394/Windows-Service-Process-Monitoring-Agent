import psutil
import json
from config import BLACKLIST_FILE
from alerts import blacklist_alert
from logger import write_log

# Store previously running processes
previous_processes = set()


def load_blacklist():
    """
    Load blacklisted process names from blacklist.json
    """
    try:
        with open(BLACKLIST_FILE, "r") as file:
            return set(json.load(file))
    except Exception as e:
        print("Error loading blacklist:", e)
        return set()


BLACKLIST = load_blacklist()


def get_running_processes():
    """
    Returns a set of all running process names.
    """
    processes = set()

    for proc in psutil.process_iter(['name']):
        try:
            if proc.info["name"]:
                processes.add(proc.info["name"].lower())
        except:
            pass

    return processes


def monitor_processes():
    """
    Detect new, stopped and blacklisted processes.
    """

    global previous_processes

    current_processes = get_running_processes()

    # First run
    if not previous_processes:
        previous_processes = current_processes

    # New processes
    new_processes = current_processes - previous_processes

    # Stopped processes
    stopped_processes = previous_processes - current_processes

    # Log new processes
    for process in new_processes:
        print(f"[NEW] {process}")
        write_log("info", f"New Process Started : {process}")

    # Log stopped processes
    for process in stopped_processes:
        print(f"[STOPPED] {process}")
        write_log("info", f"Process Stopped : {process}")

    # Blacklist detection
    for process in current_processes:
        if process in BLACKLIST:
            blacklist_alert(process)

    previous_processes = current_processes

    return sorted(current_processes)