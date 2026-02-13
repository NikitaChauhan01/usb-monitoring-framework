from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime
import os
import time

SIZE_LIMIT_MB = 50  # threshold

class USBFileMonitor(FileSystemEventHandler):

    def on_created(self, event):
        if not event.is_directory:

            file_size = os.path.getsize(event.src_path) / (1024 * 1024)
            timestamp = datetime.now()

            if file_size > SIZE_LIMIT_MB:
                alert = "⚠️ LARGE TRANSFER DETECTED"
            else:
                alert = "File copied"

            print(f"[{alert}] {event.src_path} ({file_size:.2f} MB)")

            with open("logs.txt", "a") as log:
                log.write(f"{timestamp} - {alert}: {event.src_path} ({file_size:.2f} MB)\n")

if __name__ == "__main__":

    usb_path = input("Enter path to monitor: ")

    event_handler = USBFileMonitor()
    observer = Observer()
    observer.schedule(event_handler, path=usb_path, recursive=True)
    observer.start()

    print("File Monitoring Started...\n")

    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
