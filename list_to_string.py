def list_to_string(lst):
    return ''.join(map(str, lst))

lst = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("List as a string:", list_to_string(lst))
