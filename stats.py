import json
import os

STATS_FILE = "stats.json"

def load_stats():

    if not os.path.exists(STATS_FILE):

        return {
            "files_scanned": 0,
            "threats_detected": 0,
            "files_quarantined": 0
        }

    with open(STATS_FILE, "r") as file:

        return json.load(file)

def save_stats(stats):

    with open(STATS_FILE, "w") as file:

        json.dump(
            stats,
            file,
            indent=4
        )

def increment_files_scanned():

    stats = load_stats()

    stats["files_scanned"] += 1

    save_stats(stats)

def increment_threats_detected():

    stats = load_stats()

    stats["threats_detected"] += 1

    save_stats(stats)

def increment_files_quarantined():

    stats = load_stats()

    stats["files_quarantined"] += 1

    save_stats(stats)
