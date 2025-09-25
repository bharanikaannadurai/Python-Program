from collections import Counter

def most_frequent(lst):
    counter = Counter(lst)
    return counter.most_common(1)[0]

lst = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Most frequent element:", most_frequent(lst))
