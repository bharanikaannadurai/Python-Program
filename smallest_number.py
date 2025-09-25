def smallest_number(lst):
    return min(lst)

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Smallst number:", smallest_number(numbers))
S