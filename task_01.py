def is_palindrome(string):
    string = string.lower()
    clean = ""
    for char in string:
        if char.isalnum():
            clean += char
    return clean == clean[::-1]
print(is_palindrome('A man, a plan, a canal: Panama'))
print(is_palindrome('Privet'))