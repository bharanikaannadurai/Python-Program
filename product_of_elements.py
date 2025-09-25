import math

def product_of_elements(lst):
    return math.prod(lst)

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Product of elements:", product_of_elements(numbers))
