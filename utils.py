def calculate_discount(price: float, discount_percent: float) -> float:
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage")
    return round(price * (1 - discount_percent / 100), 2)
