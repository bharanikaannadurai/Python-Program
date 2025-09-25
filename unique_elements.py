def unique_elements(lst):
    return list(set(lst))

lst = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Unique elements:", unique_elements(lst))
