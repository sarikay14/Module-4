list1 = [10, 20, 30, 40]

try:
    value = list1[5]
    print("Element at index 5:", value)
except IndexError:
    print("You're out of list range")
