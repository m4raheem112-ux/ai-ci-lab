def parse_orders(lines):
    """Parse lines into dictionaries with correctly typed fields."""
    orders = []
    for line in lines:
        parts = line.strip().split(",")
        if len(parts) != 4:
            raise ValueError(f"Invalid order line: {line!r}")
        order_id, item, qty, price = parts
        orders.append({"id": int(order_id), "item": item,
                       "qty": int(qty), "price": float(price)})
    return orders


def order_total(order):
    """Return qty multiplied by price, rounded to two decimals."""
    return round(order["qty"] * order["price"], 2)
