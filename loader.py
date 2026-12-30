import csv
from typing import List, Dict


def load_sales(path) -> List[Dict]:
    """
    Load sales from CSV file.
    - Converts Revenue to float
    - Normalizes Product/Salesperson: strip + title-case
    - Skips bad rows (missing/non-numeric Revenue) and prints line number + count
    - Handles missing file gracefully
    Returns list of dicts with keys: Date, Product, Salesperson, Revenue
    """
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError:
        print(f"❌ File not found: {path}")
        return []

    cleaned = []
    skipped = 0
    for i, row in enumerate(rows, start=2):  # row 1 is header, so data starts at line 2
         if None in row:
            print(f"⚠️  Row {i}: too many columns, skipping row")
            skipped += 1
            continue
         try:
            revenue = float(row["Revenue"].strip())
         except (ValueError, KeyError, AttributeError):
            print(f"⚠️  Row {i}: skipping bad Revenue value: {row.get('Revenue', 'missing')}")
            skipped += 1
            continue
         cleaned.append({
            "Date": row.get("Date", "").strip(),
            "Product": row.get("Product", "").strip().title(),
            "Salesperson": row.get("Salesperson", "").strip().title(),
            "Revenue": revenue,
        })

    if skipped:
        print(f"⚠️  Skipped {skipped} bad row(s).")
    return cleaned