import random

def get_numbers_ticket(min: int, max: int, quantity: int):
    try:
        if quantity > (max - min + 1):
            print("quantity is more than amount of numbers")
            return
        ticket = random.sample(range(min, max + 1), quantity)
        return ticket
    except TypeError:
        print("incorrect type, use int")

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("your lottery numbers:", lottery_numbers)