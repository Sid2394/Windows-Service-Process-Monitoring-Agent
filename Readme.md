# Windows Service & Process Monitoring Agent

## Project Overview

The Windows Service & Process Monitoring Agent is a Python-based cybersecurity monitoring tool designed to monitor the health and activity of a Windows system. It provides real-time information about CPU usage, memory usage, disk usage, running processes, Windows services, and security alerts. The application also logs monitoring data in both LOG and CSV formats for future analysis.

---

## Features

- Real-time CPU Monitoring
- Real-time Memory Monitoring
- Disk Usage Monitoring
- Running Process Monitoring
- Windows Service Monitoring
- Blacklisted Process Detection
- Monitoring Dashboard
- System Information Display
- Top CPU Consuming Processes
- Log File Generation
- CSV Export
- Monitoring Summary
- Configurable Settings

---

## Technologies Used

- Python 3.x
- psutil
- colorama
- tabulate
- JSON
- CSV

---

## Project Structure

```
Windows-Service-Monitor/

├── alerts.py
├── blacklist.json
├── config.py
├── cpu_monitor.py
├── csv_logger.py
├── dashboard.py
├── disk_monitor.py
├── logger.py
├── main.py
├── memory_monitor.py
├── process_monitor.py
├── service_monitor.py
├── settings.json
├── summary.py
├── system_info.py
├── top_processes.py

├── logs/
│   ├── monitor.log
│   └── monitor.csv

├── screenshots/

├── report/

├── ppt/

├── README.md

└── requirements.txt
```

---

## Installation

Install all required libraries using:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the application using:

```bash
python main.py
```

---

## Output

The application provides:

- Live system monitoring
- Running processes
- Windows services
- Security alerts
- CSV logging
- Monitoring summary

---

## Future Scope

- Email alerts
- GUI version
- Remote monitoring
- Network monitoring
- Email reporting
- Database integration

---

## Author

SIDDHANT UNIYAL
B.E.(Computer Science & Engineering)

Chandigarh University

---

## License

This project is developed for educational purposes.