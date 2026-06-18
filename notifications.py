from PyQt5.QtWidgets import QMessageBox

def threat_popup(parent, filename):

    QMessageBox.warning(
        parent,
        "Knox Security Alert",
        f"""
Threat Detected!

File:
{filename}

Action Taken:
File Quarantined
"""
    )

def scan_complete_popup(parent):

    QMessageBox.information(
        parent,
        "Scan Complete",
        "Knox Security has completed scanning."
    )