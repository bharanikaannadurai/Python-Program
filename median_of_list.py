def median(lst):
    lst.sort()
    n = len(lst)
    if n % 2 == 0:
        return (lst[n//2 - 1] + lst[n//2]) / 2
    else:
        return lst[n//2]

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
print("Median:", median(numbers))
