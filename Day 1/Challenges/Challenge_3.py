def second_largest(numbers):

    if len(set(numbers)) < 2:
        return None
    else:
        largest = numbers[0]
        second  = numbers[0]
        
        for number in numbers:
            if number > largest:
                second = largest
                largest = number
            elif number > second:
                second = number            
    return second

print(second_largest([-10, -20, -5, -30]))

[5,5,5,5]
[10]
[10, 4, 7, 20, 15, 20]
[]
[-10, -20, -5, -30]
