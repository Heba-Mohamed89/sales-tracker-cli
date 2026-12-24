# Sales Trackers CLI

A lightweight Python command-line tool for tracking daily orders and generating a clean summary report.

## Features
- Calculates total orders, total sales, and average order value (with zero-division protection).
- Tracks the highest and lowest order amounts (using `None` initialization to avoid comparison bugs).
- Normalizes user input with `.strip().lower()` and supports exiting with `0` or `done`.
- Handles invalid inputs gracefully using `try / except ValueError` and `continue` without crashing.

## How to Run
```bash
python3 sales_trackers.py
```

## Example Session
```text
order_amount: 500
order_amount: 200
order_amount: 300
order_amount: kub
Invalid input. please enter anumber.
order_amount: 20
order_amount: 0
------------------------------
total orders:4
total sales:1020.00
average order:255.00
highest order: 500.00
lowest order: 20.00
```

## Future Improvements
- Export daily reports to a `CSV` or `TXT` file.
- Add validation to reject negative order values (unless refunds are explicitly supported).
