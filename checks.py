
import validator


# Check 1:
# Hand calculation: 2 * 150.0 = 300.0
order = {
    "order_id": "T001",
    "quantity": "2",
    "price": "150.0",
    "status": "paid"
}

result = validator.validate_order(order)
print(result["total"] == 300.0)


# Check 2:
# Exactly 500 should be classified as large.
print(validator.classify_order(500) == "large")


# Check 3:
# 499.99 should be classified as medium.
print(validator.classify_order(499.99) == "medium")


# Check 4:
# Quantity zero must raise ValueError.
invalid_order = {
    "order_id": "T002",
    "quantity": "0",
    "price": "100",
    "status": "paid"
}

try:
    validator.validate_order(invalid_order)

except ValueError:
    print(True)

else:
    print(False)


# Check 5:
# An empty list has no revenue and no status counts.
print(validator.summarize([]) == (0.0, {}))
