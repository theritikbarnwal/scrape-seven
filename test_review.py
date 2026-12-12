def add_item(item, items=[]):
    items.append(item)
    return items


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def divide(a, b):
    return a / b


def get_first_element(data):
    return data[0]

def calculate_discount(price, discount):
    return price - (price * discount / 100)


def get_user_email(user):
    return user["email"].lower()


def calculate_percentage(value, total):
    return (value / total) * 100
