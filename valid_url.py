import re

def is_valid_url(url):
    pattern = r"^(https?://)?([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,6}(/.*)?$"
    return re.match(pattern, url) is not None

url = input("Enter a URL: ")
if is_valid_url(url):
    print(url, "is a valid URL.")
else:
    print(url, "is not a valid URL.")
