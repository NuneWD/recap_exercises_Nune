"""
Python Recap Exercises (2.5 Hours)
This exercise sheet is designed as a recap for beginner Python students. The difficulty gradually
increases from basic syntax to simple functions. Students are encouraged to write and test each
exercise in the Python interpreter or an editor.
"""

"""
1. Basics & Printing (20 minutes)
1 Print "Hello, World!" to the screen.
2 Print your name on one line and your age on another line.
3 Print the result of 10 + 5, 10 - 5, 10 * 5, and 10 / 5.
4 Print the following text exactly as shown:
Python is fun!
"""

# 1
print("Hello, World!")

# 2
print("Nune")
print(39)

# 3
print(10 + 5)
print(10 - 5)
print(10 * 5)
print(10 / 5)

# 4
print("Python is fun!")


"""
2. Variables & Data Types (20 minutes)
1 Create a variable for your name and another for your age. Print them.
2 Create two integer variables and print their sum.
3 Create a float variable and print it.
4 Change the value of a variable and print it again.
"""

# 1
name = "Nune"
age = 39
print(name, age)

# 2
a = 10
b = 20
print(a + b)

# 3
pi = 3.14
print(pi)

# 4
age = 40
print(age)


"""
3. User Input (20 minutes)
1 Ask the user for their name and print a greeting.
2 Ask the user for two numbers and print their sum.
3 Ask the user for their age and print how old they will be next year.
"""

# 1
name = input("Enter your name: ")
print("Hello,", name)

# 2
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum:", num1 + num2)

# 3
age = int(input("Enter your age: "))
print("Next year you will be", age + 1)


"""
4. Conditions (if / else) (30 minutes)
1 Ask the user for a number and check if it is even or odd.
2 Ask the user for their age. If age is 18 or older, print "Adult", otherwise print "Minor".
3 Ask the user for a number and check if it is positive, negative, or zero.
"""

# 1
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2
age = int(input("Enter your age: "))
if age >= 18:
    print("Adult")
else:
    print("Minor")

# 3
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


"""
5. Loops (for & while) (30 minutes)
1 Use a for loop to print numbers from 1 to 10.
2 Use a while loop to print numbers from 10 to 1.
3 Print only even numbers between 1 and 20.
4 Ask the user for a number and print its multiplication table (1 to 10).
"""

# 1
for i in range(1, 11):
    print(i)

# 2
i = 10
while i >= 1:
    print(i)
    i -= 1

# 3
for i in range(2, 21, 2):
    print(i)

# 4
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)


"""
6. Lists (25 minutes)
1 Create a list of 5 numbers and print the list.
2 Print the first and last elements of the list.
3 Add a new number to the list and print the updated list.
4 Use a loop to print each element in the list.
"""

# 1
numbers = [1, 2, 3, 4, 5]
print(numbers)

# 2
print(numbers[0])
print(numbers[-1])

# 3
numbers.append(6)
print(numbers)

# 4
for n in numbers:
    print(n)


"""
7. Functions (30 minutes)
1 Write a function called print_hello() that prints "Hello!".
2 Write a function that takes a name as a parameter and prints a greeting.
3 Write a function that takes two numbers and returns their sum.
4 Write a function that checks if a number is even or odd.
"""

# 1
def print_hello():
    print("Hello!")

print_hello()

# 2
def greet(name):
    print("Hello,", name)

greet("Nune")

# 3
def add(a, b):
    return a + b

print(add(5, 3))

# 4
def even_or_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(even_or_odd(7))


"""
8. Small Practice Tasks (Optional / Remaining Time)
1 Write a function that returns the maximum of two numbers.
2 Write a function that takes a list of numbers and returns their average.
3 Create a simple menu-driven program using functions.
"""

# 1
def maximum(a, b):
    if a > b:
        return a
    else:
        return b

print(maximum(10, 20))

# 2
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([1, 2, 3, 4, 5]))

# 3
def menu():
    print("1. Say Hello")
    print("2. Add numbers")
    print("3. Exit")

while True:
    menu()
    choice = input("Choose an option: ")

    if choice == "1":
        print("Hello!")
    elif choice == "2":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Sum:", a + b)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
