def add_stock(stock, item, qty):
    if qty <= 0:
        raise ValueError("qty must be positive")
    stock[item] = stock.get(item, 0) + qty
    return stock[item]


def remove_stock(stock, item, qty):
    if qty <= 0:
        raise ValueError("qty must be positive")
    available = stock.get(item, 0)
    if qty > available:
        raise ValueError("requested quantity exceeds stock")
    stock[item] = available - qty
    return stock[item]


def low_stock(stock, threshold):
    return {item: qty for item, qty in stock.items() if qty < threshold}
