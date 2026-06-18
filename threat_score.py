def calculate_threat_score(
    content,
    file_path
):

    score = 0

    critical_patterns = [

        "powershell -enc",
        "CreateObject",
        "WScript.Shell",
        "base64_decode(",
        "shell_exec(",
        "keylogger",
        "ransomware",
        "trojan",
        "backdoor"

    ]

    suspicious_patterns = [

        "cmd.exe",
        "eval(",
        "system(",
        "exec(",
        "payload"

    ]

    content_lower = content.lower()

    for pattern in critical_patterns:

        if pattern.lower() in content_lower:

            score += 25

    for pattern in suspicious_patterns:

        if pattern.lower() in content_lower:

            score += 10

    return score


def classify_threat(
    score
):

    if score >= 75:

        return "CRITICAL"

    elif score >= 40:

        return "HIGH"

    elif score >= 15:

        return "MEDIUM"

    elif score > 0:

        return "LOW"

    return "SAFE"