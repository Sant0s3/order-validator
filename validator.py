
ALLOWED_STATUSES = {"paid", "pending", "shipped", "cancelled"}


def validate_order(order):
   

    quantity = int(order["quantity"])
    price = float(order["price"])
    status = order["status"].strip().lower()

    if quantity <= 0:
        raise ValueError(f"Invalid quantity: {order['quantity']}")

    if price <= 0:
        raise ValueError(f"Invalid price: {order['price']}")

    if status not in ALLOWED_STATUSES:
        raise ValueError(f"Invalid status: {status}")

    total = round(quantity * price, 2)

    cleaned_order = {
        "order_id": order["order_id"],
        "quantity": quantity,
        "price": price,
        "status": status,
        "total": total
    }

    return cleaned_order


def classify_order(total):

    if total >= 500:
        return "large"
    elif total >= 200:
        return "medium"
    else:
        return "small"


def summarize(valid_orders):

    paid_revenue = 0.0
    status_counts = {}

    for order in valid_orders:

        if order["status"] == "paid":
            paid_revenue += order["total"]

        status = order["status"]
        status_counts[status] = status_counts.get(status, 0) + 1

    paid_revenue = round(paid_revenue, 2)

    return paid_revenue, status_counts
