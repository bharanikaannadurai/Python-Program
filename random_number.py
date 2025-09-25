import random

def random_number(start, end):
    return random.randint(start, end)

start = int(input("Enter the starting range: "))
end = int(input("Enter the ending range: "))
print("Random number:", random_number(start, end))
