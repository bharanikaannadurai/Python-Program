def common_characters(str1, str2):
    return set(str1) & set(str2)

string1 = input("Enter first string: ")
string2 = input("Enter second string: ")
print("Common characters:", common_characters(string1, string2))
