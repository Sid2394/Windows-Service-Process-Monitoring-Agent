import json

# -----------------------------
# Load Settings
# -----------------------------

with open("settings.json", "r") as file:
    settings = json.load(file)

# -----------------------------
# Monitoring Settings
# -----------------------------

MONITOR_INTERVAL = settings["monitor_interval"]

CPU_THRESHOLD = settings["cpu_threshold"]

MEMORY_THRESHOLD = settings["memory_threshold"]

DISK_THRESHOLD = settings["disk_threshold"]

SHOW_TOP_PROCESSES = settings["show_top_processes"]

LOG_LEVEL = settings["log_level"]

# -----------------------------
# Files
# -----------------------------

LOG_FILE = "logs/monitor.log"

BLACKLIST_FILE = "blacklist.json"