from datetime import datetime

LOG_FILE = "logs/antivirus.log"

def log_event(message):
    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(LOG_FILE, "a") as log:
        log.write(
            f"[{timestamp}] {message}\n"
        )
