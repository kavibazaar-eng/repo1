def calculate_total(price, quantity):
    if price < 0:
        return 0

    return price * quantity


def calculate_discount(total, discount):
    return total - (total * discount / 100)


# Test
print(calculate_total(100, 2))
print(calculate_discount(200, 10))
