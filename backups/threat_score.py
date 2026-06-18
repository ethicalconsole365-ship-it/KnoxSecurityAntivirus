def calculate_threat_score(content, file_path):
    score = 0

    suspicious_extensions = [
        ".bat",
        ".vbs",
        ".ps1",
        ".cmd",
        ".scr",
        ".exe"
    ]

    dangerous_keywords = [
        "powershell -enc",
        "cmd.exe /c",
        "shutdown -s",
        "Invoke-Expression",
        "wget http",
        "base64_decode"
    ]

    for ext in suspicious_extensions:
        if file_path.endswith(ext):
            score += 20

    for keyword in dangerous_keywords:
        if keyword.lower() in content.lower():
            score += 30

    return min(score, 100)

def classify_threat(score):

    if score <= 30:
        return "LOW"

    elif score <= 60:
        return "MEDIUM"

    elif score <= 80:
        return "HIGH"

    else:
        return "CRITICAL"
