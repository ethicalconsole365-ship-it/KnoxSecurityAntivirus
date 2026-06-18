# Knox Security Antivirus

Knox Security is a desktop antivirus application built with Python and PyQt5, developed as an academic project. It combines signature-based detection with heuristic analysis to identify potentially malicious files, and includes tools for quarantine management and safe file inspection.

## Features

- **File & Folder Scanning** — scan individual files, entire folders, or run a full system scan
- **Heuristic Detection** — flags suspicious files based on behavioral and structural indicators, not just known signatures
- **Signature-Based Matching** — cross-references files against a maintained signature database (`signatures.txt`)
- **Quarantine Manager** — isolate detected threats, then restore or permanently delete them from a dedicated interface
- **Sandbox Analysis** — inspect a file's SHA256 hash, size, extension risk, and suspicious keywords without executing it
- **Real-Time Protection** — monitors the file system for new or modified files as they appear
- **USB Monitor** — detects and scans removable drives when connected
- **Scan Reports** — view historical scan logs pulled directly from the `logs/` directory
- **Dashboard UI** — live stats panel (files scanned, threats found, items quarantined) with a dark cyber-security theme

## Tech Stack

- **Language:** Python 3
- **GUI Framework:** PyQt5
- **File System Monitoring:** Watchdog
- **System Info:** psutil

## Project Structure

```
KnoxSecurity/
├── gui.py                 # Main application entry point and UI
├── assets/                 # Icons, logo, and splash screen images
├── signatures.txt          # Known threat signature database
├── logs/                    # Scan history and reports
└── requirements.txt        # Python dependencies
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ethicalconsole365-ship-it/KnoxSecurityAntivirus.git
   cd KnoxSecurityAntivirus
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python3 gui.py
   ```

   > **Linux/Wayland users:** if you see a Wayland-related warning, run instead:
   > ```bash
   > QT_QPA_PLATFORM=xcb python3 gui.py
   > ```

## Usage

Launch the app and use the control panel at the bottom of the window:

| Action | Description |
|---|---|
| Scan File | Scan a single selected file |
| Full System Scan | Scan the entire system |
| Scan Folder | Scan a chosen directory |
| Quarantine | Open the quarantine manager |
| Sandbox Analysis | Inspect a file safely without running it |
| View Reports | Browse past scan logs |
| USB Monitor | Watch for removable drive insertions |
| Real-Time Protection | Toggle continuous file monitoring |
| Exit | Close the application |

## Disclaimer

This project was built for academic purposes to demonstrate antivirus application design, GUI development, and basic malware-detection concepts. It is not intended to replace commercial antivirus software for production use.

## License

This project is open-sourced for educational use.