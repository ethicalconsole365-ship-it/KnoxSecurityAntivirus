import os
import shutil

QUARANTINE_FOLDER = "quarantine"

def list_quarantined_files():

    if not os.path.exists(QUARANTINE_FOLDER):
        print("No quarantine folder found.")
        return

    files = os.listdir(QUARANTINE_FOLDER)

    if not files:
        print("No quarantined files.")
        return

    print("\n=== QUARANTINED FILES ===")

    for i, file in enumerate(files, start=1):
        print(f"{i}. {file}")

def restore_file(filename):

    source = os.path.join(
        QUARANTINE_FOLDER,
        filename
    )

    destination = filename

    if os.path.exists(source):

        shutil.move(
            source,
            destination
        )

        print(
            f"[RESTORED] {filename}"
        )

    else:

        print(
            "File not found."
        )

def delete_file(filename):

    target = os.path.join(
        QUARANTINE_FOLDER,
        filename
    )

    if os.path.exists(target):

        os.remove(target)

        print(
            f"[DELETED] {filename}"
        )

    else:

        print(
            "File not found."
        )
