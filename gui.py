import sys
import os
import subprocess

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QFileDialog,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QSplashScreen,
    QDialog,
    QListWidget,
    QListWidgetItem,
    QAbstractItemView
)

from PyQt5.QtGui import (
    QIcon,
    QPixmap,
    QFont
)

from PyQt5.QtCore import Qt, QTimer

from scanner import scan_file
from stats import load_stats


# ─────────────────────────────────────────
#  QUARANTINE MANAGER DIALOG
# ─────────────────────────────────────────

class QuarantineDialog(QDialog):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setWindowTitle("Knox Security — Quarantine Manager")
        self.setGeometry(300, 150, 650, 500)
        self.setWindowIcon(QIcon("assets/knox_icon.png"))

        self.setStyleSheet(
            """
            QDialog {
                background-color: #111111;
                color: white;
            }
            QLabel {
                color: cyan;
                font-size: 15px;
                font-weight: bold;
                padding: 8px;
            }
            QListWidget {
                background-color: #000000;
                color: #00ff00;
                border: 2px solid cyan;
                border-radius: 8px;
                font-size: 13px;
                padding: 5px;
            }
            QPushButton {
                background-color: #001f2e;
                color: cyan;
                border: 2px solid cyan;
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: cyan;
                color: black;
            }
            """
        )

        layout = QVBoxLayout()

        title = QLabel("QUARANTINE VAULT")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.file_list = QListWidget()
        self.file_list.setSelectionMode(QAbstractItemView.SingleSelection)
        layout.addWidget(self.file_list)

        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: white; font-size: 12px;")
        layout.addWidget(self.status_label)

        btn_layout = QHBoxLayout()

        restore_btn = QPushButton("RESTORE FILE")
        restore_btn.clicked.connect(self.restore_file)
        btn_layout.addWidget(restore_btn)

        delete_btn = QPushButton("DELETE FILE")
        delete_btn.clicked.connect(self.delete_file)
        btn_layout.addWidget(delete_btn)

        refresh_btn = QPushButton("REFRESH")
        refresh_btn.clicked.connect(self.load_quarantine)
        btn_layout.addWidget(refresh_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

        self.load_quarantine()


    def load_quarantine(self):

        self.file_list.clear()
        quarantine_path = "quarantine"

        if not os.path.exists(quarantine_path):
            self.status_label.setText("Quarantine folder not found.")
            return

        files = os.listdir(quarantine_path)

        if not files:
            self.status_label.setText("Quarantine is empty.")
            return

        for f in files:
            self.file_list.addItem(QListWidgetItem(f))

        self.status_label.setText(f"{len(files)} file(s) in quarantine.")


    def restore_file(self):

        selected = self.file_list.currentItem()

        if not selected:
            QMessageBox.warning(self, "Knox Security", "Select a file to restore.")
            return

        filename = selected.text()
        src = os.path.join("quarantine", filename)
        dst = os.path.join(os.path.expanduser("~"), "Desktop", filename)

        try:
            import shutil
            shutil.move(src, dst)
            QMessageBox.information(self, "Knox Security", f"Restored to Desktop:\n{filename}")
            self.load_quarantine()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


    def delete_file(self):

        selected = self.file_list.currentItem()

        if not selected:
            QMessageBox.warning(self, "Knox Security", "Select a file to delete.")
            return

        filename = selected.text()
        filepath = os.path.join("quarantine", filename)

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Permanently delete:\n{filename}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:

            try:
                os.remove(filepath)
                QMessageBox.information(self, "Knox Security", f"Deleted: {filename}")
                self.load_quarantine()

            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))


# ─────────────────────────────────────────
#  SANDBOX ANALYSIS DIALOG
# ─────────────────────────────────────────

class SandboxDialog(QDialog):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setWindowTitle("Knox Security — Sandbox Analysis")
        self.setGeometry(300, 150, 700, 550)
        self.setWindowIcon(QIcon("assets/knox_icon.png"))

        self.setStyleSheet(
            """
            QDialog {
                background-color: #111111;
                color: white;
            }
            QLabel {
                color: cyan;
                font-size: 15px;
                font-weight: bold;
                padding: 8px;
            }
            QTextEdit {
                background-color: #000000;
                color: #00ff00;
                border: 2px solid cyan;
                border-radius: 8px;
                font-size: 13px;
                padding: 8px;
            }
            QPushButton {
                background-color: #001f2e;
                color: cyan;
                border: 2px solid cyan;
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: cyan;
                color: black;
            }
            """
        )

        layout = QVBoxLayout()

        title = QLabel("SANDBOX ANALYSIS — Safe File Inspection")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setPlaceholderText("Select a file to analyze safely in the sandbox...")
        layout.addWidget(self.console)

        btn_layout = QHBoxLayout()

        select_btn = QPushButton("SELECT FILE TO ANALYZE")
        select_btn.clicked.connect(self.analyze_file)
        btn_layout.addWidget(select_btn)

        clear_btn = QPushButton("CLEAR")
        clear_btn.clicked.connect(self.console.clear)
        btn_layout.addWidget(clear_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)


    def analyze_file(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select File For Sandbox Analysis"
        )

        if not file_path:
            return

        self.console.append(f"\n[SANDBOX] Analyzing: {file_path}\n")

        try:
            # File metadata
            size = os.path.getsize(file_path)
            ext = os.path.splitext(file_path)[1].lower()
            self.console.append(f"  File Size   : {size} bytes")
            self.console.append(f"  Extension   : {ext}")

            # SHA256 hash
            import hashlib
            sha = hashlib.sha256()
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    sha.update(chunk)
            self.console.append(f"  SHA256 Hash : {sha.hexdigest()}")

            # Check for dangerous extensions
            dangerous = [".exe", ".bat", ".vbs", ".ps1", ".cmd", ".scr", ".jar"]
            if ext in dangerous:
                self.console.append(f"\n  [WARNING] Dangerous extension detected: {ext}")
            else:
                self.console.append(f"\n  [OK] Extension appears safe.")

            # Read file strings (text-based)
            suspicious_keywords = [
                "malware", "trojan", "worm", "virus", "ransomware",
                "exploit", "payload", "shellcode", "keylogger",
                "rm -rf", "del /f", "format c:", "powershell -enc"
            ]

            self.console.append("\n  [SCANNING] Checking for suspicious strings...")
            found_any = False

            try:
                with open(file_path, "r", errors="ignore") as f:
                    content = f.read().lower()
                    for keyword in suspicious_keywords:
                        if keyword in content:
                            self.console.append(f"  [THREAT] Found keyword: '{keyword}'")
                            found_any = True

            except Exception:
                self.console.append("  [INFO] Binary file — string scan skipped.")

            if not found_any:
                self.console.append("  [OK] No suspicious strings found.")

            self.console.append("\n[SANDBOX ANALYSIS COMPLETE]\n")

        except Exception as e:
            self.console.append(f"[ERROR] {e}")


# ─────────────────────────────────────────
#  REPORTS DIALOG
# ─────────────────────────────────────────

class ReportsDialog(QDialog):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setWindowTitle("Knox Security — Scan Reports")
        self.setGeometry(300, 150, 700, 550)
        self.setWindowIcon(QIcon("assets/knox_icon.png"))

        self.setStyleSheet(
            """
            QDialog {
                background-color: #111111;
                color: white;
            }
            QLabel {
                color: cyan;
                font-size: 15px;
                font-weight: bold;
                padding: 8px;
            }
            QTextEdit {
                background-color: #000000;
                color: #00ff00;
                border: 2px solid cyan;
                border-radius: 8px;
                font-size: 12px;
                padding: 8px;
            }
            QPushButton {
                background-color: #001f2e;
                color: cyan;
                border: 2px solid cyan;
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: cyan;
                color: black;
            }
            """
        )

        layout = QVBoxLayout()

        title = QLabel("SCAN REPORTS & LOGS")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.log_view = QTextEdit()
        self.log_view.setReadOnly(True)
        layout.addWidget(self.log_view)

        btn_layout = QHBoxLayout()

        load_btn = QPushButton("LOAD LOGS")
        load_btn.clicked.connect(self.load_logs)
        btn_layout.addWidget(load_btn)

        clear_btn = QPushButton("CLEAR VIEW")
        clear_btn.clicked.connect(self.log_view.clear)
        btn_layout.addWidget(clear_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

        self.load_logs()


    def load_logs(self):

        self.log_view.clear()
        logs_dir = "logs"

        if not os.path.exists(logs_dir):
            self.log_view.setText("No logs directory found.")
            return

        log_files = [f for f in os.listdir(logs_dir) if f.endswith(".txt") or f.endswith(".log")]

        if not log_files:
            self.log_view.setText("No log files found.")
            return

        for log_file in sorted(log_files):
            path = os.path.join(logs_dir, log_file)
            self.log_view.append(f"===== {log_file} =====\n")
            try:
                with open(path, "r") as f:
                    self.log_view.append(f.read())
            except Exception as e:
                self.log_view.append(f"[ERROR reading {log_file}] {e}")
            self.log_view.append("\n")


# ─────────────────────────────────────────
#  MAIN KNOX SECURITY GUI
# ─────────────────────────────────────────

class KnoxSecurityGUI(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Knox Security Antivirus V1.0")
        self.setWindowIcon(QIcon("assets/knox_icon.png"))
        self.resize(1000, 800)

        self.init_ui()


    def init_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(30, 20, 30, 20)


        # ── Logo ──
        self.logo = QLabel()
        pixmap = QPixmap("assets/knox_logo.png")
        self.logo.setPixmap(
            pixmap.scaled(260, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )
        self.logo.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.logo)


        # ── Title ──
        title = QLabel("KNOX SECURITY ANTIVIRUS")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet("color: cyan; padding: 10px;")
        main_layout.addWidget(title)


        # ── Statistics Panel ──
        self.stats_label = QLabel()
        self.stats_label.setAlignment(Qt.AlignCenter)
        self.stats_label.setStyleSheet(
            """
            background-color: #222;
            color: white;
            padding: 10px;
            border-radius: 10px;
            font-size: 14px;
            """
        )
        main_layout.addWidget(self.stats_label)
        self.update_stats()


        # ── Scan Console ──
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        self.log_box.setStyleSheet(
            """
            background-color: #000000;
            color: #00ff00;
            border: 2px solid cyan;
            border-radius: 10px;
            font-size: 13px;
            padding: 10px;
            """
        )
        self.log_box.setPlaceholderText("Knox Security Scan Console...")
        self.log_box.setMinimumHeight(300)
        main_layout.addWidget(self.log_box)


        # ── Button Row 1: Core Scan Actions ──
        row1 = QHBoxLayout()

        self.scan_button = QPushButton("SCAN FILE")
        self.scan_button.clicked.connect(self.scan_selected_file)
        row1.addWidget(self.scan_button)

        self.full_scan_button = QPushButton("FULL SYSTEM SCAN")
        self.full_scan_button.clicked.connect(self.full_system_scan)
        row1.addWidget(self.full_scan_button)

        self.folder_scan_button = QPushButton("SCAN FOLDER")
        self.folder_scan_button.clicked.connect(self.scan_selected_folder)
        row1.addWidget(self.folder_scan_button)

        main_layout.addLayout(row1)


        # ── Button Row 2: Tools ──
        row2 = QHBoxLayout()

        self.quarantine_button = QPushButton("QUARANTINE")
        self.quarantine_button.clicked.connect(self.open_quarantine)
        row2.addWidget(self.quarantine_button)

        self.sandbox_button = QPushButton("SANDBOX ANALYSIS")
        self.sandbox_button.clicked.connect(self.open_sandbox)
        row2.addWidget(self.sandbox_button)

        self.reports_button = QPushButton("VIEW REPORTS")
        self.reports_button.clicked.connect(self.open_reports)
        row2.addWidget(self.reports_button)

        main_layout.addLayout(row2)


        # ── Button Row 3: Monitor & Exit ──
        row3 = QHBoxLayout()

        self.usb_button = QPushButton("USB MONITOR")
        self.usb_button.clicked.connect(self.open_usb_monitor)
        row3.addWidget(self.usb_button)

        self.realtime_button = QPushButton("REAL-TIME PROTECTION")
        self.realtime_button.clicked.connect(self.open_realtime_monitor)
        row3.addWidget(self.realtime_button)

        self.exit_button = QPushButton("EXIT KNOX SECURITY")
        self.exit_button.clicked.connect(self.close)
        self.exit_button.setStyleSheet(
            """
            QPushButton {
                background-color: #3a0000;
                color: #ff4444;
                border: 2px solid #ff4444;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #ff4444;
                color: black;
            }
            """
        )
        row3.addWidget(self.exit_button)

        main_layout.addLayout(row3)


        # ── Global Theme ──
        self.setStyleSheet(
            """
            QWidget {
                background-color: #111111;
                color: white;
            }
            QPushButton {
                background-color: #001f2e;
                color: cyan;
                border: 2px solid cyan;
                border-radius: 8px;
                padding: 12px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: cyan;
                color: black;
            }
            QTextEdit {
                background-color: black;
                color: #00ff00;
            }
            """
        )

        self.setLayout(main_layout)


    # ─────────────────────────────────────
    #  STATS
    # ─────────────────────────────────────

    def update_stats(self):

        try:
            stats = load_stats()
            self.stats_label.setText(
                f"  FILES SCANNED: {stats.get('files_scanned', 0)}     "
                f"THREATS DETECTED: {stats.get('threats_detected', 0)}     "
                f"FILES QUARANTINED: {stats.get('files_quarantined', 0)}  "
            )
        except Exception as error:
            self.stats_label.setText("Statistics unavailable")
            print(f"[STATS ERROR] {error}")


    # ─────────────────────────────────────
    #  SCAN: Single File
    # ─────────────────────────────────────

    def scan_selected_file(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select File To Scan"
        )

        if file_path:
            self.log_box.append(f"\n[SCAN STARTED] {file_path}")
            try:
                result = scan_file(file_path)
                self.log_box.append(result)
                self.log_box.append("[SCAN COMPLETED]\n")
                self.update_stats()
            except Exception as error:
                QMessageBox.critical(self, "Scan Error", str(error))


    # ─────────────────────────────────────
    #  SCAN: Folder
    # ─────────────────────────────────────

    def scan_selected_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self, "Select Folder To Scan"
        )

        if not folder:
            return

        self.log_box.append(f"\n[FOLDER SCAN STARTED] {folder}")
        count = 0

        for root, dirs, files in os.walk(folder):
            for file in files:
                path = os.path.join(root, file)
                try:
                    result = scan_file(path)
                    self.log_box.append(result)
                    count += 1
                except Exception as error:
                    self.log_box.append(f"[ERROR] {error}")

        self.log_box.append(f"\n[FOLDER SCAN COMPLETED] — {count} file(s) scanned\n")
        self.update_stats()


    # ─────────────────────────────────────
    #  SCAN: Full System
    # ─────────────────────────────────────

    def full_system_scan(self):

        self.log_box.append("\n[FULL SYSTEM SCAN STARTED]")
        count = 0

        for root, dirs, files in os.walk("."):
            for file in files:
                path = os.path.join(root, file)
                try:
                    result = scan_file(path)
                    self.log_box.append(result)
                    count += 1
                except Exception as error:
                    self.log_box.append(f"[ERROR] {error}")

        self.log_box.append(f"\n[FULL SYSTEM SCAN COMPLETED] — {count} file(s) scanned\n")
        self.update_stats()


    # ─────────────────────────────────────
    #  OPEN: Quarantine Manager
    # ─────────────────────────────────────

    def open_quarantine(self):
        dialog = QuarantineDialog(self)
        dialog.exec_()


    # ─────────────────────────────────────
    #  OPEN: Sandbox Analysis
    # ─────────────────────────────────────

    def open_sandbox(self):
        dialog = SandboxDialog(self)
        dialog.exec_()


    # ─────────────────────────────────────
    #  OPEN: Reports / Logs
    # ─────────────────────────────────────

    def open_reports(self):
        dialog = ReportsDialog(self)
        dialog.exec_()


    # ─────────────────────────────────────
    #  OPEN: USB Monitor
    # ─────────────────────────────────────

    def open_usb_monitor(self):

        self.log_box.append("\n[USB MONITOR] Launching...")

        try:
            subprocess.Popen(
                ["python3", "usb_monitor.py"],
                cwd=os.getcwd()
            )
            self.log_box.append("[USB MONITOR] Running in background.")
        except FileNotFoundError:
            QMessageBox.warning(
                self,
                "USB Monitor",
                "usb_monitor.py not found.\nMake sure it is in your KnoxSecurity folder."
            )


    # ─────────────────────────────────────
    #  OPEN: Real-Time Monitor
    # ─────────────────────────────────────

    def open_realtime_monitor(self):

        self.log_box.append("\n[REAL-TIME PROTECTION] Launching...")

        try:
            subprocess.Popen(
                ["python3", "realtime_monitor.py"],
                cwd=os.getcwd()
            )
            self.log_box.append("[REAL-TIME PROTECTION] Active — monitoring your system.")
        except FileNotFoundError:
            QMessageBox.warning(
                self,
                "Real-Time Protection",
                "realtime_monitor.py not found.\nMake sure it is in your KnoxSecurity folder."
            )


# ─────────────────────────────────────────
#  SPLASH SCREEN + STARTUP
# ─────────────────────────────────────────

if __name__ == "__main__":

    app = QApplication(sys.argv)

    # Launch main window directly — no splash crash
    window = KnoxSecurityGUI()
    window.show()

    sys.exit(app.exec_())