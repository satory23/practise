def count_words(string):
    string = string.lower()

    words = {}
    current_word = ""

    for char in string:
        if char.isalpha():
            current_word += char
        else:
            if current_word:
                if current_word in words:
                    words[current_word] += 1
                else:
                    words[current_word] = 1
                current_word = ""

    if current_word:
        if current_word in words:
            words[current_word] += 1
        else:
            words[current_word] = 1

    return words
print(count_words("A man, a plan, a canal -- Panama"))
print(count_words("Doo bee doo bee doo"))
