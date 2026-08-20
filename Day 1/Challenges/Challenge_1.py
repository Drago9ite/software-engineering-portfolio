items = ["apple", "banana", "apple", "orange", "banana", "apple"]


def count_frequecny(items):
    counts = {}
    for item in items:
        if item in counts:
            counts[item] = counts[item] + 1
        else:
            counts[item] = 1
    return counts
print(count_frequecny(items))