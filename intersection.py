def list_intersection(list1, list2):
    return list(set(list1) & set(list2))

list1 = [int(x) for x in input("Enter first list of numbers separated by space: ").split()]
list2 = [int(x) for x in input("Enter second list of numbers separated by space: ").split()]
print("Intersection of lists:", list_intersection(list1, list2))
