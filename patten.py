# 16. Star pattern
print("Pattern 1:")
for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

# 17. Number pattern
print("\nPattern 2:")
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()
    
# 18. Multiplication tables (1 to 5)
print("\nMultiplication Tables (1 to 5):")
for i in range(1, 6):
    print(f"\nTable of {i}:")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
        
# 19. Alphabet pattern
print("\nPattern 3:")
for i in range(3):
    for j in ['A', 'B', 'C']:
        print(j, end=" ")
    print()
    
# 20. Number grid (1 to 9)
print("\nPattern 4:")
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()
    
# Take input string
text = input("Enter a string: ")

# 21. Count total characters
count_chars = 0
for ch in text:
    count_chars += 1
print("\nTotal characters:", count_chars)

# 22. Count vowels
vowels = "aeiouAEIOU"
count_vowels = 0
for ch in text:
    if ch in vowels:
        count_vowels += 1
print("Vowels:", count_vowels)

# 23. Count consonants
count_consonants = 0
for ch in text:
    if ch.isalpha() and ch not in vowels:
        count_consonants += 1
print("Consonants:", count_consonants)

# 24. Reverse string using loop
reverse = ""
for ch in text:
    reverse = ch + reverse
print("Reversed string:", reverse)

# 25. Check palindrome
if text == reverse:
    print("Palindrome: Yes")
else:
    print("Palindrome: No")
    
# Section 5: String Slicing (26–30)

# Section 5: String Slicing (26–30)

# Take input string
text = input("Enter a string: ")

# 26. First 5 characters
print("\nFirst 5 characters:", text[:5])

# 27. Last 3 characters
print("Last 3 characters:", text[-3:])

# 28. Reverse string using slicing
print("Reversed string:", text[::-1])

# 29. Every 2nd character
print("Every 2nd character:", text[::2])

# 30. Remove first and last character
print("Without first and last character:", text[1:-1])
