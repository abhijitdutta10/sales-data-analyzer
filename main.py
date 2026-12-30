from pathlib import Path
from typing import Dict

from loader import load_sales
from analysis import (
    number_of_sales,
    total_revenue,
    average_revenue,
    highest_sale,
    lowest_sale,
    totals_by,
    best_by,
)


def fmt(amount: float) -> str:
    """Format money: 267200.0 -> '267,200.00'"""
    return f"{amount:,.2f}"


def show_overview(sales: list):
    sales_count = number_of_sales(sales)
    total = total_revenue(sales)
    avg = average_revenue(sales)
    best = highest_sale(sales)
    worst = lowest_sale(sales)
    print(f"\n📊 Overview")
    print(f"   Number of sales: {sales_count}")
    print(f"   Total revenue: {fmt(total)}")
    print(f"   Average revenue: {fmt(avg)}")
    if best:
        print(
            f"   Highest sale: {fmt(best['Revenue'])} ({best['Product']}, {best['Salesperson']}, {best['Date']})"
        )
    if worst:
        print(
            f"   Lowest sale: {fmt(worst['Revenue'])} ({worst['Product']}, {worst['Salesperson']}, {worst['Date']})"
        )


def show_by_product(sales: list):
    totals = totals_by(sales, "Product")
    best = best_by(totals)
    print(f"\n📦 Revenue by product (sorted by total):")
    for p in sorted(totals, key=totals.get, reverse=True):
        print(f"   {p}: {fmt(totals[p])}")
    if best:
        print(f"   Best product: {best} ({fmt(totals[best])})")


def show_by_salesperson(sales: list):
    totals = totals_by(sales, "Salesperson")
    best = best_by(totals)
    print(f"\n👥 Revenue by salesperson (sorted by total):")
    for p in sorted(totals, key=totals.get, reverse=True):
        print(f"   {p}: {fmt(totals[p])}")
    if best:
        print(f"   Best salesperson: {best} ({fmt(totals[best])})")


def show_monthly(sales: list):
    monthly: Dict[str, float] = {}
    for s in sales:
        m = s["Date"][:7]  # e.g. '2026-01'
        monthly[m] = monthly.get(m, 0) + s["Revenue"]
    print(f"\n🗓️  Revenue by month (sorted):")
    for m in sorted(monthly):
        print(f"   {m}: {fmt(monthly[m])}")


def main():
    # The CSV is looked up next to main.py, whatever folder the terminal is in
    csv_path = Path(__file__).parent / "data" / "sales.csv"
    sales = load_sales(csv_path)
    if not sales:
        print("No data loaded. Exiting.")
        return

    while True:
        print("\n--- Sales Data Analyzer ---")
        print("1. Overview")
        print("2. By product")
        print("3. By salesperson")
        print("4. Monthly")
        print("0. Exit")
        choice = input("Choose option: ").strip()
        if choice == "0":
            print("Goodbye! 👋")
            break
        elif choice == "1":
            show_overview(sales)
        elif choice == "2":
            show_by_product(sales)
        elif choice == "3":
            show_by_salesperson(sales)
        elif choice == "4":
            show_monthly(sales)
        else:
            print("❓ Unknown choice. Enter 0–4.")


if __name__ == "__main__":
    main()