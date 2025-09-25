import math

def is_perfect_square(num):
    return int(math.sqrt(num)) ** 2 == num

num = int(input("Enter a number: "))
if is_perfect_square(num):
    print(num, "is a perfect square.")
else:
    print(num, "is not a perfect square.")
