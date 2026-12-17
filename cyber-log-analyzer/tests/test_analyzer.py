import pandas as pd
from analyzer import analyze_logs

def test_repeated_failed_logins_are_flagged():
    logs = pd.DataFrame([
        {"timestamp": pd.Timestamp("2026-12-01 09:00"), "source_ip": "198.51.100.23",
         "username": "guest", "event_type": "login_failed", "status": "failed"},
        {"timestamp": pd.Timestamp("2026-12-01 09:01"), "source_ip": "198.51.100.23",
         "username": "guest", "event_type": "login_failed", "status": "failed"},
        {"timestamp": pd.Timestamp("2026-12-01 09:02"), "source_ip": "198.51.100.23",
         "username": "guest", "event_type": "login_failed", "status": "failed"},
    ])
    findings = analyze_logs(logs)
    assert len(findings) == 1
    assert findings.iloc[0]["finding"] == "Repeated failed login attempts"

def test_no_findings_for_normal_login():
    logs = pd.DataFrame([
        {"timestamp": pd.Timestamp("2026-12-01 09:00"), "source_ip": "192.0.2.10",
         "username": "alex", "event_type": "login_success", "status": "success"}
    ])
    assert analyze_logs(logs).empty
