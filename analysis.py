from typing import List, Dict, Optional

def number_of_sales(sales: List[Dict]) -> int:
    """How many sales are in the list."""
    return len(sales)


def total_revenue(sales: List[Dict]) -> float:
    """Sum of every Revenue value."""
    return sum(s["Revenue"] for s in sales)


def average_revenue(sales: List[Dict]) -> float:
    """Total divided by number of sales. Returns 0 if no sales."""
    if not sales:
        return 0.0
    return total_revenue(sales) / len(sales)


def highest_sale(sales: List[Dict]) -> Optional[Dict]:
    """Single row with largest Revenue. Returns None if no sales."""
    if not sales:
        return None
    return max(sales, key=lambda s: s["Revenue"])


def lowest_sale(sales: List[Dict]) -> Optional[Dict]:
    """Single row with smallest Revenue. Returns None if no sales."""
    if not sales:
        return None
    return min(sales, key=lambda s: s["Revenue"])


def totals_by(sales: List[Dict], column: str) -> Dict[str, float]:
    """
    Group total Revenue by column value (e.g., 'Product' or 'Salesperson').
    Returns dict like {'Laptop': 225000.0, 'Mouse': 1550.0}
    """
    totals: Dict[str, float] = {}
    for sale in sales:
        key = sale.get(column, "").strip().title()
        if key not in totals:
            totals[key] = 0.0
        totals[key] += sale["Revenue"]
    return totals


def best_by(totals: Dict[str, float]) -> str:
    """Key with the largest value. If tie, returns first encountered (via max)."""
    if not totals:
        return ""
    return max(totals, key=totals.get)