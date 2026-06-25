import psutil
from logger import write_log

# Critical Windows Services
CRITICAL_SERVICES = [
    "WinDefend",      # Windows Defender
    "wuauserv",       # Windows Update
    "Dhcp",           # DHCP Client
    "Dnscache",       # DNS Client
    "EventLog"        # Windows Event Log
]


def monitor_services():

    running_services = []
    stopped_services = []

    try:
        services = list(psutil.win_service_iter())

        for service in services:

            try:
                info = service.as_dict()

                name = info["name"]
                status = info["status"]

                if status.lower() == "running":
                    running_services.append(name)

                else:
                    stopped_services.append(name)

                # Check critical services
                if name in CRITICAL_SERVICES and status.lower() != "running":
                    print(f"[CRITICAL] {name} service is NOT running!")
                    write_log("critical", f"{name} service stopped!")

            except Exception:
                pass

    except Exception as e:
        print("Service Monitoring Error:", e)

    return {
        "running": running_services,
        "stopped": stopped_services
    }