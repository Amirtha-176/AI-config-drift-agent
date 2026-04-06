def generate_recommendations(drift_list):

    fixes = []

    for drift in drift_list:

        config = drift["config"]
        expected = drift["expected"]
        current = drift["current"]

        # Suggest reset fix
        if expected is not None:

            fixes.append(
                f"Reset {config} from {current} back to {expected}"
            )

        else:

            fixes.append(
                f"Remove unexpected configuration {config}"
            )

        # Special rules

        if "debug" in config and current is True:

            fixes.append(
                "Disable debug mode in production"
            )

        if "replicas" in config:

            fixes.append(
                "Ensure replicas meet minimum availability requirements"
            )

    return list(set(fixes))