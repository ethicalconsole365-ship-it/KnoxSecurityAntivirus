import os

from hashing import calculate_sha256

from threat_score import (
    calculate_threat_score,
    classify_threat
)

from logger import log_event

from threat_handler import (
    quarantine_file
)

from stats import increment

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

SIGNATURE_FILE = os.path.join(
    BASE_DIR,
    "signatures.txt"
)

def load_signatures():

    with open(
        SIGNATURE_FILE,
        "r"
    ) as f:

        return [
            line.strip()
            for line in f.readlines()
        ]

def scan_file(file_path):

    signatures = load_signatures()

    output = []

    try:

        with open(
            file_path,
            "r",
            errors="ignore"
        ) as file:

            content = file.read()

        increment("files_scanned")

        output.append(
            "\n========== KNOX SECURITY =========="
        )

        file_hash = calculate_sha256(
            file_path
        )

        output.append(
            f"\n[SHA256 HASH]\n{file_hash}"
        )

        score = calculate_threat_score(
            content,
            file_path
        )

        threat_level = classify_threat(
            score
        )

        output.append(
            f"\n[THREAT SCORE] {score}"
        )

        output.append(
            f"[THREAT LEVEL] {threat_level}"
        )

        detected = False

        for signature in signatures:

            if signature.lower() in content.lower():

                output.append(
                    "\n[THREAT DETECTED]"
                )

                output.append(
                    f"Signature Match: {signature}"
                )

                log_event(
                    f"Threat detected in {file_path}"
                )

                increment(
                    "threats_detected"
                )

                quarantine_file(
                    file_path
                )

                increment(
                    "files_quarantined"
                )

                output.append(
                    "[FILE QUARANTINED]"
                )

                detected = True

                break

        if not detected:

            output.append(
                "\n[SAFE] No threats found."
            )

            log_event(
                f"Safe scan completed for {file_path}"
            )

        final_output = "\n".join(output)

        print(final_output)

        return final_output

    except Exception as e:

        error_message = (
            f"[SCAN ERROR] {e}"
        )

        print(error_message)

        return error_message
