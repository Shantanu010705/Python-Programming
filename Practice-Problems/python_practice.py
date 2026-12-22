
# Python Practice Problems

# 1. Reverse a number
num = 1234
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)

# 2. Check palindrome number
num = 121
original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome")

# 3. Check prime number
num = 17
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count = count + 1

if count == 2:
    print("Prime number")
else:
    print("Not a prime number")

# 4. Fibonacci series
n = 10

a = 0
b = 1

for i in range(n):
    print(a, end=" ")

    c = a + b
    a = b
    b = c

print()

# 5. Count vowels in a string
text = "Python Programming"
count = 0

for ch in text.lower():
    if ch in "aeiou":
        count = count + 1

print("Number of vowels:", count)

# 6. Find second largest number
numbers = [10, 25, 5, 40, 30]

unique_numbers = list(set(numbers))
unique_numbers.sort()

print("Second largest:", unique_numbers[-2])

# 7. Find frequency of elements
numbers = [1, 2, 3, 2, 4, 1, 2]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] = frequency[num] + 1
    else:
        frequency[num] = 1

print("Frequency:", frequency)

# 8. Check whether two strings are anagrams
str1 = "listen"
str2 = "silent"

if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not anagrams")

# 9. Find common elements in two lists
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("Common elements:", common)

# 10. Find sum of digits
num = 456
total = 0

while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

print("Sum of digits:", total)