def get_price_for_vip(price):
    discount = price * 0.20
    return price - discount


def get_price_for_regular(price):
    discount = price * 0.10
    return price - discount


def get_price_for_student(price):
    discount = price * 0.15
    return price - discount


def get_price(price, discount_percent):
    return price - price * (discount_percent / 100)

print(get_price(1000, 20))  # 800.0
print(get_price(1000, 10))  # 900.0
print(get_price(1000, 15))  # 850.0
