numbers = [10, 20, 30, 40, 50]

print("List:", numbers)

# 31. Sum of list elements
total = 0
for num in numbers:
    total += num
print("\nSum:", total)

# 32. Maximum value in list
max_val = numbers[0]
for num in numbers:
    if num > max_val:
        max_val = num
print("Maximum value:", max_val)

# 33. Minimum value in list
min_val = numbers[0]
for num in numbers:
    if num < min_val:
        min_val = num
print("Minimum value:", min_val)

# 34. Count total elements
count = 0
for num in numbers:
    count += 1
print("Total elements:", count)

# 35. Check if element exists in list
search = int(input("\nEnter number to search: "))
found = False

for num in numbers:
    if num == search:
        found = True
        break

if found:
    print("Element found in list")
else:
    print("Element not found in list")
    
# Initial list
numbers = [10, 30, 50]
print("Initial List:", numbers)

# 36. Add 3 elements using append()
numbers.append(70)
numbers.append(20)
numbers.append(90)
print("\nAfter append:", numbers)

# 37. Insert element at specific index
numbers.insert(2, 25)   # insert 25 at index 2
print("After insert:", numbers)

# 38. Remove element using remove()
numbers.remove(30)   # removes value 30
print("After remove:", numbers)

# 39. Reverse list without using .reverse()
reversed_list = []
for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])
print("Reversed list:", reversed_list)

# 40. Sort list without using .sort() (Bubble Sort)
sorted_list = numbers.copy()

for i in range(len(sorted_list)):
    for j in range(0, len(sorted_list) - i - 1):
        if sorted_list[j] > sorted_list[j + 1]:
            # swap
            sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]

print("Sorted list:", sorted_list)