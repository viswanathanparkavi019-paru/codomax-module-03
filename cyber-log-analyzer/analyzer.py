import pandas as pd

REQUIRED_COLUMNS = ["timestamp", "source_ip", "username", "event_type", "status"]

def load_logs(source):
    """Load a CSV file and validate the columns used by this project."""
    logs = pd.read_csv(source)
    missing = [column for column in REQUIRED_COLUMNS if column not in logs.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    logs = logs.copy()
    logs["timestamp"] = pd.to_datetime(logs["timestamp"], errors="coerce")
    logs = logs.dropna(subset=["timestamp"])
    return logs

def analyze_logs(logs, failed_login_threshold=3):
    """Create simple rule-based findings from the supplied log records."""
    findings = []

    failed = logs[logs["event_type"] == "login_failed"]
    counts = failed.groupby("source_ip").size()
    for ip, count in counts.items():
        if count >= failed_login_threshold:
            findings.append({
                "severity": "Medium",
                "finding": "Repeated failed login attempts",
                "source_ip": ip,
                "details": f"{count} failed login events (threshold: {failed_login_threshold})"
            })

    admin_events = logs[
        (logs["username"].astype(str).str.lower() == "admin") &
        (logs["event_type"] == "login_success")
    ]
    for _, row in admin_events.iterrows():
        findings.append({
            "severity": "Review",
            "finding": "Successful admin login",
            "source_ip": row["source_ip"],
            "details": f"Successful admin login at {row['timestamp']}"
        })

    return pd.DataFrame(
        findings,
        columns=["severity", "finding", "source_ip", "details"]
    )
