from pathlib import Path

from analysis import total_revenue, average_revenue, highest_sale, lowest_sale, totals_by, best_by
from loader import load_sales


def test_total():
    sales = [{"Revenue": 100.0}, {"Revenue": 50.0}]
    assert total_revenue(sales) == 150.0


def test_average():
    sales = [{"Revenue": 100.0}, {"Revenue": 50.0}]
    assert average_revenue(sales) == 75.0
    assert average_revenue([]) == 0.0


def test_highest_lowest():
    sales = [
        {"Revenue": 100, "Product": "A", "Salesperson": "X", "Date": "2026-01-01"},
        {"Revenue": 200, "Product": "B", "Salesperson": "Y", "Date": "2026-01-02"},
        {"Revenue": 50, "Product": "C", "Salesperson": "Z", "Date": "2026-01-03"},
    ]
    assert highest_sale(sales)["Revenue"] == 200
    assert lowest_sale(sales)["Revenue"] == 50
    assert highest_sale([]) is None
    assert lowest_sale([]) is None


def test_totals_by():
    sales = [
        {"Revenue": 100, "Product": "Laptop"},
        {"Revenue": 200, "Product": "Mouse"},
        {"Revenue": 150, "Product": "Laptop"},
    ]
    t = totals_by(sales, "Product")
    assert t["Laptop"] == 250.0
    assert best_by(t) == "Laptop"


def test_answer_key():
    """Check values against the practice CSV in data/sales.csv"""
    sales = load_sales(Path(__file__).parent / "data" / "sales.csv")
    assert len(sales) == 12
    assert total_revenue(sales) == 267200.0
    assert round(average_revenue(sales), 2) == 22266.67
    best = highest_sale(sales)
    assert best["Revenue"] == 60000
    assert best["Product"] == "Laptop" and best["Salesperson"] == "Meena"
    worst = lowest_sale(sales)
    assert worst["Revenue"] == 700
    assert worst["Product"] == "Mouse" and worst["Salesperson"] == "Asha"
    ptotals = totals_by(sales, "Product")
    assert best_by(ptotals) == "Laptop" and ptotals["Laptop"] == 225000.0
    stotals = totals_by(sales, "Salesperson")
    assert best_by(stotals) == "Asha" and stotals["Asha"] == 128700.0
    print("✅ Answer-key checks passed!")


if __name__ == "__main__":
    test_total()
    test_average()
    test_highest_lowest()
    test_totals_by()
    test_answer_key()