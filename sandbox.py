import os
import shutil
from datetime import datetime

from threat_score import (
    calculate_threat_score,
    classify_threat
)

SANDBOX_FOLDER = "sandbox"

REPORT_FOLDER = "reports"

def analyze_file(file_path):

    try:

        if not os.path.exists(
            SANDBOX_FOLDER
        ):
            os.makedirs(
                SANDBOX_FOLDER
            )

        if not os.path.exists(
            REPORT_FOLDER
        ):
            os.makedirs(
                REPORT_FOLDER
            )

        filename = os.path.basename(
            file_path
        )

        sandbox_path = os.path.join(
            SANDBOX_FOLDER,
            filename
        )

        shutil.copy(
            file_path,
            sandbox_path
        )

        with open(
            file_path,
            "r",
            errors="ignore"
        ) as file:

            content = file.read()

        score = calculate_threat_score(
            content,
            file_path
        )

        threat_level = classify_threat(
            score
        )

        report_name = (
            f"{filename}_report.txt"
        )

        report_path = os.path.join(
            REPORT_FOLDER,
            report_name
        )

        with open(
            report_path,
            "w"
        ) as report:

            report.write(
                "========== KNOX SECURITY ==========\n"
            )

            report.write(
                "SANDBOX ANALYSIS REPORT\n\n"
            )

            report.write(
                f"File: {filename}\n"
            )

            report.write(
                f"Threat Score: {score}\n"
            )

            report.write(
                f"Threat Level: {threat_level}\n"
            )

            report.write(
                f"Analysis Time: {datetime.now()}\n"
            )

        print(
            "\n[SANDBOX ANALYSIS COMPLETE]"
        )

        print(
            f"[REPORT GENERATED] {report_path}"
        )

    except Exception as e:

        print(
            f"[SANDBOX ERROR] {e}"
        )

if __name__ == "__main__":

    target = input(
        "Enter file to analyze: "
    )

    analyze_file(target)
