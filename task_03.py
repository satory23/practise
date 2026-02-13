def max_odd(array):
    max_value = None

    for item in array:
        if isinstance(item, (int, float)):
            try:
                num = float(item)
                if num % 2 != 0:
                    if num == int(num):
                        num = int(num)
                    if max_value is None or num > max_value:
                        max_value = num
            except:
                continue

    return max_value
print(max_odd([1, 2, 3, 4, 4]))
print(max_odd([21.0, 2, 3, 4, 4]))
print(max_odd(['ololo', 2, 3, 4, [1, 2], None]))
print(max_odd(['ololo', 'fufufu']))
print(max_odd([2, 2, 4]))