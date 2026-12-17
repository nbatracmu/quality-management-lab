def calculate_total(quantity, price):
    if quantity < 0:
        raise ValueError("Invalid quantity")
    return quantity * price
