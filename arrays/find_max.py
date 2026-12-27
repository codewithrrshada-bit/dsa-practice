def find_max(numbers):
    if not numbers:
        return None

    largest = numbers[0]

    for number in numbers[1:]:
        if number > largest:
            largest = number

    return largest


print(find_max([3, 1, 8, 2]))
