def average(lst):
    return sum(lst) / len(lst) if lst else 0

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Average:", average(numbers))
