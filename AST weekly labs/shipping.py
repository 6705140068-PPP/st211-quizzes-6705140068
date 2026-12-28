def calculate_shipping(weight, express=False):
    if weight <= 0:
        raise ValueError("Weight must be a positive number")

    if weight <= 5:
        cost = 10
    elif weight <= 10:
        cost = 20
    else:
     if weight > 100:
        cost = weight * 2 + 50
     else:
        cost = 30

    if express:
        cost += 10

    return cost

def free_shipping_eligible(amount):
    return amount <= 1000