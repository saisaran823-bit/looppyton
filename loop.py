# Section 1: Loop Basics (1–10)

# 1. Print numbers from 1 to 50
print("1 to 50:")
for i in range(1, 51):
    print(i)

# 2. Print even numbers from 1 to 100
print("\nEven numbers (1 to 100):")
for i in range(2, 101, 2):
    print(i)

# 3. Print odd numbers from 1 to 100
print("\nOdd numbers (1 to 100):")
for i in range(1, 101, 2):
    print(i)

# 4. Multiplication table of 7
print("\nMultiplication Table of 7:")
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

# 5. Sum of numbers from 1 to 100
total = 0
for i in range(1, 101):
    total += i
print("\nSum of numbers from 1 to 100:", total)

# 6. Print numbers in reverse from 50 to 1
print("\nReverse from 50 to 1:")
for i in range(50, 0, -1):
    print(i)

# 7. Count numbers divisible by 3 (1–100)
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("\nCount of numbers divisible by 3:", count)

# 8. Squares of numbers from 1 to 10
print("\nSquares (1 to 10):")
for i in range(1, 11):
    print(i * i)

# 9. Cubes of first 10 numbers
print("\nCubes (1 to 10):")
for i in range(1, 11):
    print(i ** 3)

# 10. Input n, print numbers from 1 to n
n = int(input("\nEnter a number: "))
print(f"Numbers from 1 to {n}:")
for i in range(1, n + 1):
    print(i)
    
# Section 2: While Loop (11–15)

# 11. Print numbers from 1 to 20
print("1 to 20 using while:")
i = 1
while i <= 20:
    print(i)
    i += 1

# 12. Factorial of a number
num = int(input("\nEnter a number to find factorial: "))
fact = 1
i = 1
while i <= num:
    fact *= i
    i += 1
print("Factorial =", fact)

# 13. Reverse a number
num = int(input("\nEnter a number to reverse: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed number =", reverse)

# 14. Count digits in a number
num = int(input("\nEnter a number to count digits: "))
count = 0

if num == 0:
    count = 1
else:
    while num > 0:
        count += 1
        num //= 10

print("Number of digits =", count)

# 15. Keep asking input until user enters "stop"
print("\nType 'stop' to end:")
while True:
    user_input = input("Enter something: ")
    if user_input.lower() == "stop":
        break
    
