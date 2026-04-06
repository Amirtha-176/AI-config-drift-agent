def analyze_risk(drift_list):

    severity = "low"
    affected_services = []

    for item in drift_list:

        config_key = item["config"]

        # Detect service name
        service = config_key.split(".")[0]

        if service not in affected_services:
            affected_services.append(service)

        # Risk rules

        if "debug" in config_key and item["current"] is True:
            severity = "high"

        if "replicas" in config_key:
            severity = "high"

        if "port" in config_key and severity != "high":
            severity = "medium"

    return severity, affected_services