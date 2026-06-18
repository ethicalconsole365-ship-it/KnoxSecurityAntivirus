import os


REPORT_FOLDER = "reports"


def get_reports():

    if not os.path.exists(
        REPORT_FOLDER
    ):
        return []

    return sorted(
        os.listdir(REPORT_FOLDER)
    )


def view_report(filename):

    path = os.path.join(
        REPORT_FOLDER,
        filename
    )

    if os.path.exists(path):

        with open(
            path,
            "r"
        ) as report:

            print(
                "\n========== REPORT CONTENT ==========\n"
            )

            print(
                report.read()
            )

    else:

        print(
            "[ERROR] Report not found."
        )


def delete_report(filename):

    path = os.path.join(
        REPORT_FOLDER,
        filename
    )

    if os.path.exists(path):

        os.remove(path)

        print(
            f"[DELETED] {filename}"
        )

    else:

        print(
            "[ERROR] Report not found."
        )


def show_report_menu():

    while True:

        reports = get_reports()

        print(
            "\n========== KNOX SECURITY SCAN HISTORY =========="
        )

        if not reports:

            print(
                "No scan reports found."
            )

        else:

            for index, report in enumerate(
                reports,
                1
            ):

                print(
                    f"{index}. {report}"
                )

        print(
            "\n1. View Report"
        )

        print(
            "2. Delete Report"
        )

        print(
            "3. Refresh"
        )

        print(
            "4. Exit"
        )


        choice = input(
            "\nSelect Option: "
        )


        if choice == "1":

            filename = input(
                "Enter report filename: "
            ).strip()

            view_report(
                filename
            )


        elif choice == "2":

            filename = input(
                "Enter report filename: "
            ).strip()

            if filename:

                delete_report(
                    filename
                )

            else:

                print(
                    "[ERROR] No filename entered."
                )


        elif choice == "3":

            continue


        elif choice == "4":

            print(
                "\nExiting Scan History..."
            )

            break


        else:

            print(
                "[ERROR] Invalid option."
            )


if __name__ == "__main__":

    show_report_menu()