from stats import get_stats

stats = get_stats()

print("\n===== KNOX SECURITY STATS =====")

for key, value in stats.items():
    print(f"{key}: {value}")
