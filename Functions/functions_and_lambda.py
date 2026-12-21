
# Functions and Lambda Practice

# 1. Simple function
def greet():
    print("Hello, welcome to Python")


greet()


# 2. Function with parameters
def add(a, b):
    return a + b


result = add(10, 20)
print("Addition:", result)


# 3. Check even or odd using function
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


print(check_even_odd(15))


# 4. Function with default argument
def student_info(name, branch="Computer Engineering"):
    print("Name:", name)
    print("Branch:", branch)


student_info("Shantanu")


# 5. Find factorial using function
def factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact


print("Factorial:", factorial(5))


# 6. Find largest of three numbers
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


print("Largest:", largest(10, 25, 15))


# 7. Lambda function
square = lambda x: x * x

print("Square:", square(5))


# 8. Lambda with map
numbers = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * 2, numbers))

print("Doubled numbers:", result)


# 9. Lambda with filter
numbers = [10, 15, 20, 25, 30]

result = list(filter(lambda x: x % 2 == 0, numbers))

print("Even numbers:", result)
