import os

from scanner import scan_file

def full_system_scan(start_path):

    print(
        "\n[KNOX SECURITY FULL SYSTEM SCAN STARTED]"
    )

    for root, dirs, files in os.walk(
        start_path
    ):

        for file in files:

            file_path = os.path.join(
                root,
                file
            )

            try:

                print(
                    f"\n[SCANNING] {file_path}"
                )

                scan_file(file_path)

            except Exception as e:

                print(
                    f"[SCAN ERROR] {e}"
                )

    print(
        "\n[FULL SYSTEM SCAN COMPLETE]"
    )

if __name__ == "__main__":

    target = input(
        "Enter directory to scan: "
    )

    full_system_scan(target)
