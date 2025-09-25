def range_of_list(lst):
    return max(lst) - min(lst)

lst = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Difference between largest and smallest elements:", range_of_list(lst))
