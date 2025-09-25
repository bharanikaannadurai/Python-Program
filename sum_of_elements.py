def sum_of_elements(lst):
    return sum(lst)

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Sum of elements:", sum_of_elements(numbers))
