import sys
import os

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QFileDialog,
    QTextEdit,
    QVBoxLayout
)

from scanner import scan_file
from stats import load_stats


class KnoxSecurityGUI(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Knox Security AV"
        )

        self.setGeometry(
            300,
            200,
            800,
            650
        )

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        title = QLabel(
            "KNOX SECURITY ANTIVIRUS"
        )

        title.setStyleSheet(
            """
            font-size: 24px;
            font-weight: bold;
            color: cyan;
            padding: 10px;
            """
        )

        layout.addWidget(title)

        self.stats_label = QLabel()

        self.stats_label.setStyleSheet(
            """
            font-size: 14px;
            color: white;
            padding: 10px;
            """
        )

        layout.addWidget(
            self.stats_label
        )

        self.refresh_stats()

        refresh_button = QPushButton(
            "Refresh Statistics"
        )

        refresh_button.clicked.connect(
            self.refresh_stats
        )

        layout.addWidget(
            refresh_button
        )

        self.log_box = QTextEdit()

        self.log_box.setReadOnly(True)

        self.log_box.setStyleSheet(
            """
            background-color: black;
            color: lime;
            font-size: 14px;
            padding: 10px;
            """
        )

        layout.addWidget(
            self.log_box
        )

        scan_button = QPushButton(
            "Scan File"
        )

        scan_button.clicked.connect(
            self.scan_selected_file
        )

        layout.addWidget(
            scan_button
        )

        full_scan_button = QPushButton(
            "Full System Scan"
        )

        full_scan_button.clicked.connect(
            self.full_scan
        )

        layout.addWidget(
            full_scan_button
        )

        self.setStyleSheet(
            """
            background-color: #111;
            color: white;
            """
        )

        self.setLayout(layout)

    def refresh_stats(self):

        stats = load_stats()

        self.stats_label.setText(
            f"""
Files Scanned: {stats['files_scanned']}
Threats Detected: {stats['threats_detected']}
Files Quarantined: {stats['files_quarantined']}
"""
        )

    def scan_selected_file(self):

        file_path, _ = QFileDialog.getOpenFileName()

        if file_path:

            self.log_box.append(
                "\n[SCANNING FILE]"
            )

            self.log_box.append(
                file_path
            )

            result = scan_file(
                file_path
            )

            self.log_box.append(
                result
            )

            self.log_box.append(
                "\n[SCAN COMPLETE]"
            )

            self.refresh_stats()

    def full_scan(self):

        self.log_box.append(
            "\n[FULL SYSTEM SCAN STARTED]"
        )

        for root, dirs, files in os.walk("."):

            for file in files:

                file_path = os.path.join(
                    root,
                    file
                )

                try:

                    result = scan_file(
                        file_path
                    )

                    self.log_box.append(
                        result
                    )

                except Exception as e:

                    self.log_box.append(
                        f"[ERROR] {e}"
                    )

        self.log_box.append(
            "\n[FULL SCAN COMPLETE]"
        )

        self.refresh_stats()


app = QApplication(
    sys.argv
)

window = KnoxSecurityGUI()

window.show()

sys.exit(
    app.exec_()
)
