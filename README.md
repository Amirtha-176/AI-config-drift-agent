AI Configuration Drift Detection Agent

This project detects configuration drift between
expected system configuration and current configuration.

Features

- YAML / JSON config parsing
- Drift detection
- Risk severity analysis
- Automated fix recommendations
- Service impact analysis

Run Instructions

1. Install dependencies

pip install -r requirements.txt

2. Run the agent

python main.py

Output Format

{
  "drift_detected": [],
  "severity_level": "",
  "recommended_fixes": [],
  "affected_services": []
}