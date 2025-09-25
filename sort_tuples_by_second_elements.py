def sort_by_second_element(lst):
    return sorted(lst, key=lambda x: x[1])

lst = [(1, 3), (3, 2), (2, 1)]
print("Sorted list by second element:", sort_by_second_element(lst))
