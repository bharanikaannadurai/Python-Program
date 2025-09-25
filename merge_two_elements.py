def merge_lists(list1, list2):
    return dict(zip(list1, list2))

keys = [input(f"Enter key {i+1}: ") for i in range(3)]
values = [input(f"Enter value {i+1}: ") for i in range(3)]

print("Merged dictionary:", merge_lists(keys, values))
