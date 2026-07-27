import random

def get_numbers_ticket(min: int, max: int, quantity: int):
    try:
        if min < 1 or max > 1000:
                print("amount must be between 1 and 1000")
                return
        
        if quantity > (max - min + 1):
            print("quantity is more than amount of numbers")
            return
        ticket = random.sample(range(min, max + 1), quantity)
        return ticket
    except TypeError:
        print("incorrect type, use int")
        return

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("your lottery numbers:", lottery_numbers)