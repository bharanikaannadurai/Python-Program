def is_all_digits(s):
    return s.isdigit()

string = input("Enter a string: ")
if is_all_digits(string):
    print(string, "contains only digits.")
else:
    print(string, "does not contain only digits.")
