import math

def gcd_of_list(lst):
    return math.gcd(*lst)

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("GCD of the list:", gcd_of_list(numbers))
