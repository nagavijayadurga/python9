## Create a Python program that asks the user for their age and then uses conditional statements to determine and print whether the user is eligible to vote (assuming the voting age is 18 years old).

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


####Write a Python function that takes a grade (as a percentage) as input and uses conditional statements to return the corresponding letter grade (A for 90-100%, B for 80-89%, C for 70-79%, D for 60-69%, and F for below 60%).
score = float(input("Enter your percentage: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print("Your grade is:", grade)

#####Develop a simple calculator program in Python that uses conditional statements to perform different mathematical operations (addition, subtraction, multiplication, division) based on the user's choice.

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    print("Result:", num1 + num2)

elif operation == "-":
    print("Result:", num1 - num2)

elif operation == "*":
    print("Result:", num1 * num2)

elif operation == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operation")

####Implement a Python program that generates a random number between 1 and 100 and uses conditional statements to guess whether the number is odd or even, providing feedback to the user.


import random

number = random.randint(1, 100)

guess = input("Guess odd or even: ").lower()

if number % 2 == 0:
    result = "even"
else:
    result = "odd"

print("Number:", number)

if guess == result:
    print("Correct!")
else:
    print("Wrong!")

