from stats import load_stats

stats = load_stats()

print(
    "\n========== KNOX SECURITY STATS ==========\n"
)

print(
    f"Files Scanned: {stats['files_scanned']}"
)

print(
    f"Threats Detected: {stats['threats_detected']}"
)

print(
    f"Files Quarantined: {stats['files_quarantined']}"
)

print()
