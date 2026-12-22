# Object Oriented Programming Practice

# 1. Creating a class and object
class BasicStudent:

    def display(self):
        print("This is a student class")

s1 = BasicStudent()
s1.display()

# 2. Constructor
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Shantanu", 21)
s2 = Student("Rahul", 20)

s1.show_details()
s2.show_details()

# 3. Student marks and result
class Result:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_result(self):
        if self.marks >= 40:
            print(self.name, "has passed")
        else:
            print(self.name, "has failed")

r1 = Result("Amit", 75)
r2 = Result("Sneha", 35)

r1.calculate_result()
r2.calculate_result()

# 4. Inheritance
class Person:

    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)

class InheritedStudent(Person):

    def study(self):
        print(self.name, "is studying")

s = InheritedStudent("Shantanu")

s.show_name()
s.study()

# 5. Encapsulation
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance = self.__balance + amount

    def show_balance(self):
        print("Balance:", self.__balance)

account = BankAccount(1000)

account.deposit(500)
account.show_balance()