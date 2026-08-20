def remove_duplicates(items):
    new_input = []
    for item in items:
        if not(item in new_input):
            new_input.append(item)
    return new_input
print(remove_duplicates([4, 2, 7, 4, 2, 9, 7, 1]))