def connect_dicts(dict1, dict2):
    sum1 = sum(dict1.values())
    sum2 = sum(dict2.values())

    if sum1 > sum2:
        main_dict = dict1
        second_dict = dict2
    else:
        main_dict = dict2
        second_dict = dict1

    result = {}

    for key, value in main_dict.items():
        if value >= 10:
            result[key] = value

    for key, value in second_dict.items():
        if value >= 10 and key not in result:
            result[key] = value

    sorted_items = sorted(result.items(), key=lambda x: x[1])
    return dict(sorted_items)

print(connect_dicts({ "a": 2, "b": 12 }, { "c": 11, "e": 5 }))
print(connect_dicts({ "a": 13, "b": 9, "d": 11 }, { "c": 12, "a": 15 }))
print(connect_dicts({ "a": 14, "b": 12 }, { "c": 11, "a": 15 }))