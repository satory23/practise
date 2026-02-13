def combine_anagrams(words_array):
    groups = {}

    for word in words_array:
        key = ''.join(sorted(word.lower()))
        if key in groups:
            groups[key].append(word)
        else:
            groups[key] = [word]

    return list(groups.values())
print(combine_anagrams(["cars", "for", "potatoes", "racs", "four", "scar",
"creams", "scream"]))
