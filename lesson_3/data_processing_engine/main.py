import os

from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics

DATA_PATH = "data/sales.csv"
REPORT_PATH = "reports/sales_report.txt"


def main():
    analytics = SalesAnalytics()

    for chunk in read_sales(DATA_PATH):
        for row in chunk:
            try:
                sale = Sale(row)
            except ValueError as e:
                print(f"Missing string id={row.get('id')}: {e}")
                continue
            analytics.add_sale(sale)

    report = analytics.build_report()
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print(f"Attempts to create an order: {Sale.total_attempts}")
    print(f"Successfully created: {Sale.created_count}")


if __name__ == "__main__":
    main()