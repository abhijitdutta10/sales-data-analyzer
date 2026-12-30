# Sales Data Analyzer

A command-line Python program that reads a sales CSV file and answers
basic business questions about it. It uses core Python only (no external
libraries), as the first step towards a Pandas version.

## Features

- Number of sales, total revenue and average revenue
- Highest and lowest sale
- Revenue by product and by salesperson, with the best of each
- Revenue by month
- Skips rows with a bad Revenue value and reports them
- Automated tests that check results against known answers
- Skips rows with extra columns and reports them

## How to run

Requires Python 3.

```bash
python3 main.py
```

Choose an option from the menu:

```
1. Overview
2. By product
3. By salesperson
4. Monthly
0. Exit
```

Run the tests:

```bash
python3 test_analysis.py
```

## Expected CSV format

The file `data/sales.csv` needs these columns:

```
Date,Product,Salesperson,Revenue
2026-01-05,Laptop,Asha,55000
```

## Sample output (option 1)

```
📊 Overview
   Number of sales: 12
   Total revenue: 267,200.00
   Average revenue: 22,266.67
   Highest sale: 60,000.00 (Laptop, Meena, 2026-02-15)
   Lowest sale: 700.00 (Mouse, Asha, 2026-02-26)
```

## Project structure

| File | Purpose |
|---|---|
| `loader.py` | Reads and cleans the CSV |
| `analysis.py` | Calculations (return values, no printing) |
| `main.py` | Menu and printing |
| `test_analysis.py` | Tests, including an answer-key check |
| `data/sales.csv` | Practice data |

## Assumptions

- If two products or salespeople tie, the first one found is reported.
- Product and salesperson names are trimmed and title-cased, so
  "laptop " becomes "Laptop".
- A row with a missing or non-numeric Revenue is skipped, and its line
  number is printed.

## What I learne

- **Splitting code into files:** I separated the program into `loader.py`
  (reading data), `analysis.py` (calculations) and `main.py` (menu and
  printing). Calculation functions return values and only `main.py`
  prints them, which makes them easy to test.
- **Grouping with dictionaries:** `totals_by()` adds up revenue per product
  or salesperson, and `max(totals, key=totals.get)` finds the best one.
  One function works for both.
- **Testing against an answer key:** I computed the expected results
  (total 267,200.00, average 22,266.67, best product Laptop, best
  salesperson Asha) and wrote tests that check my code against them.
- **File paths:** My program first failed with "File not found" because
  `data/sales.csv` was looked up from wherever the terminal was open. I
  fixed it with `Path(__file__).parent`, so the path is based on the
  script's own location.
- **Reading errors:** I fixed `ModuleNotFoundError` (files not split up
  yet) and `ImportError` (a function missing from `analysis.py`) by
  reading the last line of the traceback first.
- **Git and GitHub:** I created a repository, made commits, and pushed to
  GitHub. I also learned that Git can find a repository in a parent
  folder, so I checked with `git rev-parse --show-toplevel` before
  committing...

## Next steps

- Handle more bad data (blank Revenue, text like "abc", missing columns)
  and test it with a broken copy of the CSV
- Add more features, such as top 3 products and sales by one salesperson
- Rebuild the analysis using Pandas (`read_csv`, `groupby`)
- Add charts with Matplotlib (revenue by product and by month)