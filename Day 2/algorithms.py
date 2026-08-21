def linear_search(numbers, target):
    comparasion = 0
    for i in range(len(numbers)):
        comparasion += 1
        index = i 
        if target == numbers[i]:
            return i, comparasion
    return -1, comparasion


def find_max(numbers):
    if len(numbers) == 0:
        return None
    largest = numbers[0]
    for i in range(len(numbers)):
        if numbers[i] > largest:
            largest = numbers[i]
    return largest


def count_occurrences(numbers, target):
    count = 0
    for i in range(len(numbers)):
        if target == numbers[i]:
            count += 1
    return count