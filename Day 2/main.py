from algorithms import (
    linear_search,
    find_max,
    count_occurrences,
)

raw = input("Enter your list of numbers: ")
parts = raw.split()
numbers = []
for i in range(len(parts)):
    integer = int(parts[i])
    numbers.append(integer)


while True:
    print("\n===== SEARCHMASTER =====")
    print("1. Linear Search")
    print("2. Find Maximum ")
    print("3. Count Occurrences")
    print("4. Show Complexity")
    print("5. Exit")

    choice = input("\nEnter Your Desired Function: ")

    if choice == "1":
        target = int(input("\nInput your target: "))
        index, comparasion = linear_search(numbers, target)
        if index == -1:
            print("\nNo value Found")
        else: 
            print("\nIndex is:",index, "Comparasion:",comparasion)

    elif choice == "2":
        value = find_max(numbers)
        if value == None:
            print("No Value Added")
        else: 
            print("Highest Value is:",value)

    elif choice == "3":
        target = int(input("Enter number to check: "))
        value = count_occurrences(numbers,target)
        print(target,"has been repeated",value, "times")

    elif choice == "4":
        print("\nAlgorithm         | Time")
        print("Linear Search     | O(n)")
        print("Find Maximum      | O(n)")
        print("Count Occurrences | O(n)")
        print("\nAll three are O(n) because in the worst case each must inspect every element in the list.")

    elif choice == "5":
        break

    else:
        print("\nInvalid Option")