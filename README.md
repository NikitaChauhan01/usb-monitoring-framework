# USB Device Control & Monitoring Framework

## 🔐 Project Overview
This project is a USB security monitoring system that detects, logs, and analyzes USB device activity to prevent unauthorized access and data exfiltration.

## 🚀 Features
- USB device detection
- Allowlist/Blocklist system
- Suspicious device alerts
- File movement monitoring
- Large file transfer detection
- Audit log generation
- Basic spoofing detection

## 🛠️ Tech Stack
- Python
- WMI
- Watchdog
- JSON

## 📂 Project Structure
- main.py → USB monitoring
- file_monitor.py → file tracking
- report_generator.py → audit reports
- allowlist.json → approved devices
- blocklist.json → blocked devices
- logs.txt → activity logs

## 🎯 Use Case
Helps detect:
- Unauthorized USB usage
- Data theft attempts
- Suspicious file transfers

## 👩‍💻 Author
Nikita Chauhan
