import requests

def check_url(url, start=1, end=10):
    result = []
    for n in range(start, end + 1):
        try:
            full_url = f"{url}{n}"
            response = requests.get(full_url, timeout=5)
            result.append((full_url, response.status_code))

        except Exception:
            result.append((full_url, "ERROR"))
    return result

def build_report(url, start=1, end=10):
    data = check_url(url, start, end)
    lines = []

    for full_url, status in data:
        if status == 200:
            lines.append(f"{full_url} → {status} [OK]")
        elif status == "ERROR":
            lines.append(f"{full_url} → ERROR")
        else:
            lines.append(f"{full_url} → {status} [WARN]")
    lines.append("")
    lines.append(f"Checked IDs: {end - start + 1}")
    return "\n".join(lines)
