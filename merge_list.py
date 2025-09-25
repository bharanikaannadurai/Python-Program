def merge_sorted_lists(list1, list2):
    return sorted(list1 + list2)

list1 = [int(x) for x in input("Enter first sorted list separated by space: ").split()]
list2 = [int(x) for x in input("Enter second sorted list separated by space: ").split()]
print("Merged and sorted list:", merge_sorted_lists(list1, list2))
