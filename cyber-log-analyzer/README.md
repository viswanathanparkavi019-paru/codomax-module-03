# 🛡️ Cyber Log Analyzer

## Codomax Digital – Cybersecurity Capstone Project

### 1. Project Overview
Cyber Log Analyzer is a beginner-friendly cybersecurity dashboard developed using Python and Streamlit. It analyzes security log files and identifies suspicious activities such as repeated failed login attempts.

### 2. Objectives
- Analyze security log records.
- Identify repeated failed login attempts.
- Display security events in a dashboard.
- Generate findings for suspicious activities.
- Allow users to download findings as CSV.

### 3. Technologies Used
- Python
- Streamlit
- Pandas
- Pytest
- GitHub

### 4. Key Features
- CSV log file upload.
- Security event analysis.
- Failed login detection.
- Suspicious activity identification.
- Interactive dashboard.
- Findings export as CSV.

### 5. Sample Log Fields
- timestamp
- source_ip
- username
- event_type
- status

### 6. Testing
Automated tests were executed using Pytest.

**Test Results:**
- Repeated failed login detection – PASSED.
- Normal login validation – PASSED.
- Total tests: 2
- Passed: 2
- Failed: 0

### 7. How to Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

### 8. Ethical Considerations
This project uses synthetic sample logs for educational purposes. Only analyze log files that you own or have explicit permission to review.

### 9. Conclusion
The Cyber Log Analyzer demonstrates how Python can be used to analyze security logs and identify suspicious login activities through a simple interactive dashboard.

**Project developed as part of the Codomax Digital Cybersecurity Internship.**
