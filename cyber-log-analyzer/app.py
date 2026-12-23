import pandas as pd
import streamlit as st
from analyzer import analyze_logs, load_logs
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
logs = load_logs(BASE_DIR / "data" / "sample_logs.csv")

st.set_page_config(page_title="Cyber Log Analyzer", page_icon="🛡️", layout="wide")
st.title("🛡️ Cyber Log Analyzer")
st.caption("A beginner-friendly dashboard for reviewing sample security logs.")

st.info(
    "This learning project uses synthetic sample logs. Only analyze logs you own "
    "or are explicitly authorized to review. It does not access networks or systems."
)

uploaded = st.file_uploader("Upload a CSV security log file", type=["csv"])
if uploaded:
    try:
        logs = load_logs(uploaded)
    except Exception as exc:
        st.error(f"Could not read this CSV: {exc}")
        st.stop()
else:
    BASE_DIR = Path(__file__).resolve().parent
    logs = load_logs(BASE_DIR / "data" / "sample_logs.csv")
    st.caption("Showing the included synthetic sample data. Upload your own authorized CSV to explore.")

findings = analyze_logs(logs)

col1, col2, col3 = st.columns(3)
col1.metric("Total events", len(logs))
col2.metric("Failed logins", int((logs["event_type"] == "login_failed").sum()))
col3.metric("Findings", len(findings))

st.subheader("Event overview")
event_counts = logs["event_type"].value_counts().rename_axis("Event type").reset_index(name="Count")
st.bar_chart(event_counts.set_index("Event type"))

st.subheader("Security findings")
if findings.empty:
    st.success("No rule-based findings in this dataset.")
else:
    st.dataframe(findings, use_container_width=True, hide_index=True)
    csv = findings.to_csv(index=False).encode("utf-8")
    st.download_button("Download findings as CSV", csv, "security_findings.csv", "text/csv")

st.subheader("Log records")
st.dataframe(logs, use_container_width=True, hide_index=True)

with st.expander("CSV format required"):
    st.code("timestamp,source_ip,username,event_type,status\n"
            "2026-12-01 09:00:00,192.0.2.10,alex,login_success,success", language="text")
    st.write("Required columns: timestamp, source_ip, username, event_type, status.")
