import time

from watchdog.observers import Observer

from watchdog.events import (
    FileSystemEventHandler
)

from scanner import scan_file

WATCH_FOLDER = "."

class KnoxMonitor(
    FileSystemEventHandler
):

    def on_created(self, event):

        if not event.is_directory:

            print(
                f"\n[NEW FILE DETECTED]"
            )

            print(event.src_path)

            scan_file(event.src_path)

observer = Observer()

observer.schedule(
    KnoxMonitor(),
    WATCH_FOLDER,
    recursive=True
)

print(
    "\n[KNOX SECURITY REAL-TIME PROTECTION ACTIVE]"
)

observer.start()

try:

    while True:
        time.sleep(1)

except KeyboardInterrupt:

    observer.stop()

observer.join()
