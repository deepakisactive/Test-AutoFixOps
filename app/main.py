def calculate_total(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be non-negative")

    return price * quantity


def is_valid_quantity(quantity):
    if not isinstance(quantity, (int, float)):
        return False
    return quantity >= 0


def calculate_discount(price, discount_percent):
    if price < 0:
        raise ValueError("Price must be non-negative")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100")

    discount_amount = price * discount_percent / 100
    return price - discount_amount


if __name__ == "__main__":
    print(calculate_total(100, 2))
