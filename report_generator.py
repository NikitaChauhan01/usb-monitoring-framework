from datetime import datetime

report_name = f"USB_Audit_Report_{datetime.now().date()}.txt"

with open("logs.txt", "r") as log:
    data = log.readlines()

total_events = len(data)
allowed = sum("ALLOWED" in line for line in data)
blocked = sum("BLOCKED" in line for line in data)
suspicious = sum("SUSPICIOUS" in line for line in data)
large = sum("LARGE TRANSFER" in line for line in data)

with open(report_name, "w") as report:
    report.write("USB SECURITY AUDIT REPORT\n")
    report.write("=========================\n\n")
    report.write(f"Generated on: {datetime.now()}\n\n")

    report.write(f"Total Events: {total_events}\n")
    report.write(f"Allowed Devices: {allowed}\n")
    report.write(f"Blocked Devices: {blocked}\n")
    report.write(f"Suspicious Devices: {suspicious}\n")
    report.write(f"Large Transfers: {large}\n\n")

    report.write("Detailed Logs:\n")
    report.writelines(data)

print(f"Report generated: {report_name}")
