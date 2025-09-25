def sum_of_even_numbers(lst):
    return sum(num for num in lst if num % 2 == 0)

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Sum of even numbers:", sum_of_even_numbers(numbers))
