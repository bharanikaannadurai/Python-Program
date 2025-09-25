def second_largest(lst):
    unique_lst = list(set(lst))
    unique_lst.sort()
    return unique_lst[-2] if len(unique_lst) > 1 else None

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Second largest number:", second_largest(numbers))
