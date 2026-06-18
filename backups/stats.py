import json
import os

STATS_FILE = "stats.json"

DEFAULT_STATS = {
    "files_scanned": 0,
    "threats_detected": 0,
    "files_quarantined": 0
}

def load_stats():
    if not os.path.exists(STATS_FILE):
        save_stats(DEFAULT_STATS)
        return DEFAULT_STATS.copy()

    with open(STATS_FILE, "r") as f:
        return json.load(f)

def save_stats(stats):
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=4)

def increment(key):
    stats = load_stats()

    if key in stats:
        stats[key] += 1

    save_stats(stats)

def get_stats():
    return load_stats()
