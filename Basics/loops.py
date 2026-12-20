
# Conditional Statements and Loops

# 1. Check whether a number is positive, negative or zero
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

# 2. Check even or odd
num = 15

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# 3. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

# 4. Multiplication table
num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 5. Sum of first 10 natural numbers
total = 0

for i in range(1, 11):
    total = total + i

print("Sum:", total)

# 6. Factorial using while loop
num = 5
fact = 1

while num > 0:
    fact = fact * num
    num = num - 1

print("Factorial:", fact)

# 7. Break example
for i in range(1, 10):
    if i == 6:
        break
    print(i)

# 8. Continue example
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
