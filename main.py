import json
import yaml

from drift_detector import detect_drift
from risk_analyzer import analyze_risk
from ai_recommender import generate_recommendations


def load_config(path):
    """
    Load YAML or JSON configuration file
    """

    if path.endswith(".json"):
        with open(path, "r") as f:
            return json.load(f)

    elif path.endswith(".yaml") or path.endswith(".yml"):
        with open(path, "r") as f:
            return yaml.safe_load(f)

    else:
        raise ValueError("Unsupported file format")


def run_agent(expected_path, current_path):

    # Load configs
    expected = load_config(expected_path)
    current = load_config(current_path)

    # Detect drift
    drift = detect_drift(expected, current)

    # Analyze risk
    severity, affected = analyze_risk(drift)

    # Generate fixes
    fixes = generate_recommendations(drift)

    result = {
        "drift_detected": drift,
        "severity_level": severity,
        "recommended_fixes": fixes,
        "affected_services": affected
    }

    return result


if __name__ == "__main__":

    result = run_agent(
        "configs/expected.yaml",
        "configs/current.yaml"
    )

    print(json.dumps(result, indent=2))