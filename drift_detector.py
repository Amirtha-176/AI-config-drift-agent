def flatten(prefix, data, out):
    """
    Flatten nested dictionary configs
    Example:
    serviceA.port = 8080
    """

    if isinstance(data, dict):
        for k, v in data.items():
            new_key = f"{prefix}.{k}" if prefix else k
            flatten(new_key, v, out)
    else:
        out[prefix] = data


def detect_drift(expected, current):

    expected_flat = {}
    current_flat = {}

    flatten("", expected, expected_flat)
    flatten("", current, current_flat)

    drift = []

    # Compare expected values
    for key in expected_flat:

        if key not in current_flat:

            drift.append({
                "config": key,
                "expected": expected_flat[key],
                "current": None
            })

        elif expected_flat[key] != current_flat[key]:

            drift.append({
                "config": key,
                "expected": expected_flat[key],
                "current": current_flat[key]
            })

    # Detect unexpected configs
    for key in current_flat:

        if key not in expected_flat:

            drift.append({
                "config": key,
                "expected": None,
                "current": current_flat[key]
            })

    return drift