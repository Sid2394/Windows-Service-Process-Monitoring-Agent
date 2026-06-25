import csv
import os
from datetime import datetime

CSV_FILE = "logs/monitor.csv"

# Create logs folder if it doesn't exist
os.makedirs("logs", exist_ok=True)


def write_csv(level, message):
    """
    Writes monitoring events into monitor.csv
    """

    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Write header only once
        if not file_exists:
            writer.writerow([
                "Date",
                "Time",
                "Severity",
                "Message"
            ])

        now = datetime.now()

        writer.writerow([
            now.strftime("%d-%m-%Y"),
            now.strftime("%H:%M:%S"),
            level.upper(),
            message
        ])