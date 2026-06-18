import os
import shutil

from stats import increment_files_quarantined

QUARANTINE_FOLDER = "quarantine"

def quarantine_file(file_path):

    try:

        if not os.path.exists(
            QUARANTINE_FOLDER
        ):
            os.makedirs(
                QUARANTINE_FOLDER
            )

        filename = os.path.basename(
            file_path
        )

        destination = os.path.join(
            QUARANTINE_FOLDER,
            filename
        )

        shutil.move(
            file_path,
            destination
        )

        increment_files_quarantined()

        print(
            f"[QUARANTINED] {filename}"
        )

        return True

    except Exception as e:

        print(
            f"[QUARANTINE ERROR] {e}"
        )

        return False
