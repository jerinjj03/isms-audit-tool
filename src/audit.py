import json

def load_controls(path="data/controls.json"):
    with open(path, "r") as f:
        return json.load(f)

def perform_audit():
    controls = load_controls()
    results = []

    for c in controls:
        print(f"\n=== Auditing Control {c['id']} - {c['name']} ===")
        implemented = int(input("Maturity (0=No, 1=Partial, 2=Full): "))
        evidence = input("Evidence provided? (yes/no): ")
        comments = input("Auditor comments: ")

        if implemented == 2:
            finding = "No Nonconformity"
        elif implemented == 1:
            finding = "Minor Nonconformity"
        else:
            finding = "Major Nonconformity"

        results.append({
            "id": c["id"],
            "name": c["name"],
            "implemented": implemented,
            "evidence": evidence,
            "comments": comments,
            "finding": finding
        })

    return results
