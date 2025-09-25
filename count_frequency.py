from collections import Counter

def count_frequency(lst):
    return Counter(lst)

lst = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Frequency of each element:", count_frequency(lst))
