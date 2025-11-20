def calculate_maturity(audit_results):
    total = len(audit_results)
    score = sum(r["implemented"] for r in audit_results)

    maturity_percentage = round((score / (total * 2)) * 100, 2)
    return maturity_percentage
