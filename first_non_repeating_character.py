from collections import Counter

def first_non_repeating_char(s):
    count = Counter(s)
    for char in s:
        if count[char] == 1:
            return char
    return None

string = input("Enter a string: ")
result = first_non_repeating_char(string)
if result:
    print("First non-repeating character:", result)
else:
    print("No non-repeating character found.")
