from scanner import scan_file

print("""
==================================
      KNOX SECURITY AV
==================================
""")

target = input(
    "Enter file path to scan: "
)

scan_file(target)

