from src.audit import perform_audit
from src.scoring import calculate_maturity
from src.report import generate_report

def main():
    print("\n=== ISO 27001 INTERNAL AUDIT TOOL ===")
    results = perform_audit()
    maturity = calculate_maturity(results)
    generate_report(results, maturity)

if __name__ == "__main__":
    main()
