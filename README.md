
# Order Validator

A Python tool that validates online shop orders, handles invalid records, and generates a summary report.

## How to Run

Run the following command from the project folder:

```bash
python main.py
```

## How to Run the Checks

```bash
python checks.py
```

## Project Files

- `validator.py`: Contains order validation, classification, and summary functions.
- `main.py`: Contains sample orders, error handling, and report generation.
- `checks.py`: Tests the functions against known cases.
- `.gitignore`: Excludes unnecessary and sensitive files.
- `README.md`: Project documentation.

## Expected Output

========== ORDER VALIDATION REPORT ==========
Orders checked: 10
Valid orders: 5
Rejected orders: 5

Paid revenue: 399.5

Valid orders per status:
paid : 2
shipped : 1
pending : 1
cancelled : 1

Valid orders per size:
large : 1
medium : 1
small : 3

Rejected orders:
B003 : Invalid quantity: 0
B004 : invalid literal for int() with base 10: 'three'
B006 : Missing field: price
B007 : Invalid price: -10
B008 : Invalid status: refunded.

## AI Assistance

I used ChatGPT to help explain Python concepts and troubleshoot code. I reviewed and tested the final implementation.
