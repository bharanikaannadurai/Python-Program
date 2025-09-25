def find_index(lst, element):
    try:
        return lst.index(element)
    except ValueError:
        return -1

lst = [int(x) for x in input("Enter numbers separated by space: ").split()]
element = int(input("Enter element to find: "))
index = find_index(lst, element)

if index != -1:
    print(f"Element {element} found at index {index}.")
else:
    print(f"Element {element} not found.")
