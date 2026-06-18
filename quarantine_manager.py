import os
import shutil

QUARANTINE_FOLDER = "quarantine"


def get_quarantined_files():

    if not os.path.exists(
        QUARANTINE_FOLDER
    ):
        return []

    return os.listdir(
        QUARANTINE_FOLDER
    )


def delete_quarantined_file(
    filename
):

    if not filename:
        return False

    file_path = os.path.join(
        QUARANTINE_FOLDER,
        filename
    )

    if (
        os.path.exists(file_path)
        and os.path.isfile(file_path)
    ):

        os.remove(
            file_path
        )

        return True

    return False


def restore_quarantined_file(
    filename,
    destination="."
):

    source_path = os.path.join(
        QUARANTINE_FOLDER,
        filename
    )

    destination_path = os.path.join(
        destination,
        filename
    )

    if os.path.exists(
        source_path
    ):

        shutil.move(
            source_path,
            destination_path
        )

        return True

    return False


def show_quarantine_menu():

    while True:

        files = get_quarantined_files()

        print(
            "\n========== KNOX SECURITY QUARANTINE =========="
        )

        if not files:

            print(
                "\nNo quarantined files found."
            )

        else:

            for index, file in enumerate(
                files,
                start=1
            ):

                print(
                    f"{index}. {file}"
                )

        print("\n1. Restore File")
        print("2. Delete File")
        print("3. Refresh")
        print("4. Exit")

        choice = input(
            "\nSelect Option: "
        )

        if choice == "1":

            filename = input(
                "Enter filename to restore: "
            ).strip()

            if restore_quarantined_file(
                filename
            ):

                print(
                    f"[RESTORED] {filename}"
                )

            else:

                print(
                    "[ERROR] File not found."
                )

        elif choice == "2":

            filename = input(
                "Enter filename to delete: "
            ).strip()

            if not filename:

                print(
                    "[ERROR] No filename entered."
                )

                continue

            if delete_quarantined_file(
                filename
            ):

                print(
                    f"[DELETED] {filename}"
                )

            else:

                print(
                    "[ERROR] File not found."
                )

        elif choice == "3":

            continue

        elif choice == "4":

            print(
                "\nExiting Quarantine Manager..."
            )

            break

        else:

            print(
                "[INVALID OPTION]"
            )


if __name__ == "__main__":

    show_quarantine_menu()