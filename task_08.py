def multiply_numbers(inputs=None):
    if inputs is None:
        return None

    if isinstance(inputs, (int, float)):
        inputs = str(inputs)
    elif isinstance(inputs, list):
        inputs = ''.join(str(x) for x in inputs)

    if not isinstance(inputs, str):
        inputs = str(inputs)

    digits = []
    for char in inputs:
        if char.isdigit():
            digits.append(int(char))

    if not digits:
        return None

    result = 1
    for digit in digits:
        result *= digit

    return result
print(multiply_numbers())
print(multiply_numbers('ss'))
print(multiply_numbers('1234'))
print(multiply_numbers('sssdd34'))
print(multiply_numbers(2.3))
print(multiply_numbers([5, 6, 4]))