def index_of_max(lst):
    return lst.index(max(lst))

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Index of maximum element:", index_of_max(numbers))
