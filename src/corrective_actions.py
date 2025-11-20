def suggest_corrective_action(finding):
    if finding == "Major Nonconformity":
        return "Immediate correction required and implement corrective actions."
    elif finding == "Minor Nonconformity":
        return "Plan correction and monitor implementation."
    else:
        return "No action required."
