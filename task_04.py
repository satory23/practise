def sort_list(lst):
    if not lst:
        return []

    min_val = min(lst)
    max_val = max(lst)

    result = []
    for num in lst:
        if num == min_val:
            result.append(max_val)
        elif num == max_val:
            result.append(min_val)
        else:
            result.append(num)

    result.append(min_val)
    return result
print(sort_list([]))
print(sort_list([2, 4, 6, 8]))
print(sort_list([1]))
print(sort_list([1, 2, 1, 3]))
