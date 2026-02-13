import wmi
import time
import json
from datetime import datetime

c = wmi.WMI()

# Load allow/block lists
with open("allowlist.json") as f:
    allowlist = json.load(f)["allowed_devices"]

with open("blocklist.json") as f:
    blocklist = json.load(f)["blocked_devices"]

seen_devices = set()

print("USB Security Monitoring Started...\n")

while True:
    current_devices = set()

    try:
        for usb in c.Win32_USBHub():
            device_id = usb.DeviceID
            current_devices.add(device_id)

            if device_id not in seen_devices:

                timestamp = datetime.now()

                # 🔹 Basic Spoofing Check
                if len(device_id) < 20:
                    status = "SPOOF SUSPECT"
                    print(f"[POSSIBLE SPOOF] {device_id}")

                # 🔹 Allowlist
                elif device_id in allowlist:
                    status = "ALLOWED"
                    print(f"[ALLOWED] {device_id}")

                # 🔹 Blocklist
                elif device_id in blocklist:
                    status = "BLOCKED"
                    print(f"[BLOCKED] {device_id}")

                # 🔹 Unknown Device
                else:
                    status = "SUSPICIOUS"
                    print(f"[SUSPICIOUS] {device_id}")

                # 🔹 Logging
                with open("logs.txt", "a") as log:
                    log.write(f"{timestamp} - {status}: {device_id}\n")

        seen_devices = current_devices

        time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        break

    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)
