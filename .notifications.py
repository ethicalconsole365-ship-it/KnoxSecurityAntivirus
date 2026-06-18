from PyQt5.QtWidgets import QMessageBox

def threat_detected_popup(parent, filename):

    QMessageBox.warning(
        parent,
        "Threat Detected",
        f"Malicious file detected:\n\n{filename}\n\nAction: Quarantined"
    )

def scan_complete_popup(parent):

    QMessageBox.information(
        parent,
        "Scan Complete",
        "Knox Security has finished scanning."
    )