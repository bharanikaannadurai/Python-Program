def common_elements(list1, list2):
    return [value for value in list1 if value in list2]

list1 = [int(x) for x in input("Enter first list of numbers separated by space: ").split()]
list2 = [int(x) for x in input("Enter second list of numbers separated by space: ").split()]
print("Common elements:", common_elements(list1, list2))
