def square_numbers(lst):
    return [num ** 2 for num in lst]

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("List of squares:", square_numbers(numbers))
