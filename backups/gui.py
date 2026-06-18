from notifications import scan_complete_popup
        self.setGeometry(
            300,
            200,
            700,
            550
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

        layout.addWidget(self.log_box)

        scan_button = QPushButton(
            "Scan File"
        )

        scan_button.clicked.connect(
            self.scan_selected_file
        )

        layout.addWidget(scan_button)

        full_scan_button = QPushButton(
            "Full System Scan"
        )

        full_scan_button.clicked.connect(
            self.full_scan
        )

        layout.addWidget(full_scan_button)

        self.setStyleSheet(
            """
            background-color: #111;
            color: white;
            """
        )

        self.setLayout(layout)

    def scan_selected_file(self):

        file_path, _ = QFileDialog.getOpenFileName()

        if file_path:

            self.log_box.append(
                "\n[SCANNING FILE]"
            )

            self.log_box.append(file_path)

            result = scan_file(file_path)

            self.log_box.append(result)

            self.log_box.append(
                "\n[SCAN COMPLETE]"
            )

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

                self.log_box.append(
                    f"\n[SCANNING] {file_path}"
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

self.update_stats_display()

scan_complete_popup(self)
app = QApplication(sys.argv)

window = KnoxSecurityGUI()

window.show()

sys.exit(app.exec_())
