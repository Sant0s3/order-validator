
import validator


orders = [
    {"order_id": "B001", "quantity": "2", "price": "150.0", "status": "paid"},
    {"order_id": "B002", "quantity": "1", "price": "99.5", "status": "Paid "},
    {"order_id": "B003", "quantity": "0", "price": "40", "status": "pending"},
    {"order_id": "B004", "quantity": "three", "price": "20", "status": "paid"},
    {"order_id": "B005", "quantity": "4", "price": "25", "status": "shipped"},
    {"order_id": "B006", "quantity": "2", "status": "paid"},
    {"order_id": "B007", "quantity": "5", "price": "-10", "status": "pending"},
    {"order_id": "B008", "quantity": "3", "price": "80", "status": "refunded"},
    {"order_id": "B009", "quantity": "1", "price": "500", "status": "PENDING"},
    {"order_id": "B010", "quantity": "10", "price": "12.5", "status": "cancelled"}
]


def main():

    valid_orders = []
    rejected = []

    # Validate every order
    for order in orders:

        try:
            cleaned_order = validator.validate_order(order)

        except ValueError as error:
            order_id = order.get("order_id", "UNKNOWN")
            rejected.append((order_id, str(error)))

        except KeyError as error:
            order_id = order.get("order_id", "UNKNOWN")
            reason = f"Missing field: {error.args[0]}"
            rejected.append((order_id, reason))

        else:
            valid_orders.append(cleaned_order)

    # Calculate summary
    paid_revenue, status_counts = validator.summarize(valid_orders)

    # Count orders by size
    size_counts = {
        "large": 0,
        "medium": 0,
        "small": 0
    }

    for order in valid_orders:
        size = validator.classify_order(order["total"])
        size_counts[size] += 1

    # Print report
    print("========== ORDER VALIDATION REPORT ==========")

    print("Orders checked:", len(orders))
    print("Valid orders:", len(valid_orders))
    print("Rejected orders:", len(rejected))

    print("\nPaid revenue:", paid_revenue)

    print("\nValid orders per status:")
    for status, count in status_counts.items():
        print(status, ":", count)

    print("\nValid orders per size:")
    for size, count in size_counts.items():
        print(size, ":", count)

    print("\nRejected orders:")
    for order_id, reason in rejected:
        print(order_id, ":", reason)


if __name__ == "__main__":
    main()
