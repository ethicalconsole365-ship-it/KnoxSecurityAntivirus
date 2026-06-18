import time
import psutil
import os

from scanner import scan_file

known_devices = set()

print(
    "\n[KNOX SECURITY USB PROTECTION ACTIVE]"
)

while True:

    partitions = psutil.disk_partitions()

    current_devices = set()

    for partition in partitions:

        if (
            "/media/" not in partition.mountpoint
            and "/run/media/" not in partition.mountpoint
        ):
            continue

        device = partition.device

        current_devices.add(device)

        if device not in known_devices:

            print(
                f"\n[USB DETECTED] {device}"
            )

            print(
                f"[MOUNTPOINT] {partition.mountpoint}"
            )

            mountpoint = partition.mountpoint

            try:

                for root, dirs, files in os.walk(
                    mountpoint
                ):

                    for file in files:

                        file_path = os.path.join(
                            root,
                            file
                        )

                        print(
                            f"\n[SCANNING] {file_path}"
                        )

                        scan_file(
                            file_path
                        )

            except Exception as e:

                print(
                    f"[USB SCAN ERROR] {e}"
                )

    known_devices = current_devices

    time.sleep(5)
