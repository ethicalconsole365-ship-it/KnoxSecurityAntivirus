import os
from datetime import datetime

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "antivirus.log")

def log_event(message):

    if not os.path.exists(LOG_FOLDER):
        os.makedirs(LOG_FOLDER)

    with open(LOG_FILE, "a") as log:

        log.write(
            f"[{datetime.now()}] {message}\n"
        )
