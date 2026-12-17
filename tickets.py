def calculate_total(quantity, price):
    if quantity <= 0:
        raise ValueError("Invalid quantity")
    if price < 0:
        raise ValueError("Price cannot be negative")
    return quantity * price
