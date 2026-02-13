def coincidence(lst = None, rng=None):
    if lst is None or rng is None:
        return []

    result = []
    start = rng.start
    stop = rng.stop

    for item in lst:
        if isinstance(item, (int, float)):
            if start <= item < stop:
                result.append(item)

    return result
print(coincidence([1, 2, 3, 4, 5], range(3, 6)))
print(coincidence())
print(coincidence([None, 1, 'foo', 4, 2, 2.5], range(1, 4)))