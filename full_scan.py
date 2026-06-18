import os

from scanner import scan_file

from stats import load_stats

from report_generator import (
    generate_scan_report
)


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

                scan_file(
                    file_path
                )

            except Exception as e:

                print(
                    f"[SCAN ERROR] {e}"
                )


    stats = load_stats()


    print(
        "\n========================================"
    )

    print(
        "KNOX SECURITY SCAN SUMMARY"
    )

    print(
        "========================================"
    )

    print(
        f"Files Scanned     : {stats['files_scanned']}"
    )

    print(
        f"Threats Detected  : {stats['threats_detected']}"
    )

    print(
        f"Files Quarantined : {stats['files_quarantined']}"
    )

    print(
        "\nStatus            : COMPLETED"
    )

    print(
        "========================================"
    )


    generate_scan_report(
        stats["files_scanned"],
        stats["threats_detected"],
        stats["files_quarantined"]
    )


    print(
        "\n[FULL SYSTEM SCAN COMPLETE]"
    )


if __name__ == "__main__":

    target = input(
        "Enter directory to scan: "
    )

    full_system_scan(
        target
    )