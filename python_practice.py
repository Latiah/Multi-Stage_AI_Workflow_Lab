phrase = "Giraffe Academy"
print(phrase.replace("Giraffe", "Elephant"))

# working with numbers

print(3*4+5)
print(10%3) # reminder
my_num =-5
print(abs(my_num))
print(pow(5,2))
print(min(7,3))
print(max(8,5))
print(round(3.7))

from math import *
print(sqrt(36))

# name = input("enter your name")
name = "atifah"
print("Hello "+ name + "!")
friends = ['kevin', 'karen', 'Jim']
print(friends[-1])
print(friends[1:])

is_male = False
is_tall = True

if is_male or is_tall:
    print("You are a tall male")
else:
    print("Youare not a male")

num1 = float(input("Enter first number: "))
op = input("Enter operator: ")
num2 = float(input("enter second number: "))

if op == "+":
    print(num1+num2)
elif op == "-":
    print(num1 - num2)
elif op == "/":
    print(num1/num2)
elif op == "*":
    print(num1 * num2)
else:
    print("invalid operator")



# Dictionary
# unique keys

monthConversions = {
    "Jan": "January",
    "Feb": "February",
    "Mar": "March",
    "Apr": "April",
    "May": "May",
    "Jun": "June",
    "July" : "July",
    "Aug": "August",
    "Sept": "September",
    "Oct": "October",
    "Nov": "November",
    "Dec": "December"
}

print(monthConversions["Oct"])
print(monthConversions.get("Dec"))

# you can use numbers too
# key value pairs

# while loops in python
i = 1
while i <= 10:
    print(i)
    i += 1
print("Done with the loop")

# Functions

def raise_to_power(base_num, pow_num):
    result = 1
    for index in range(pow_num):
        result = result * base_num
    return result
print(raise_to_power(4,3))

# 2D lists
number_grid = [[2,3,4],
[4, 5, 6],
[7,8,9],
[0]
]

print(number_grid[0][1])
# row 0 and the value at index 1 

for row in number_grid:
    for col in row:
        print(col)




# Build translator

# Giraffe language 
# vowels --> g


def translate(phrase):
    translation = ""
    for letter in phrase:
        if letter in "AEIOUaeiou":
            if letter.isupper():
                translation = translation + 'G'
            else:
                translation = translation + 'g'
        else:
            translation = translation + letter
    return translation
print(translate(input("Enter a phrase: ")))

#  comments

try:
    answer = 10/0
    number = int(input("Enter a number: "))
    print(number)
except ZeroDivisionError as err:
    print(err)
except ValueError:
    print("Invalid input")


# Reading files
# "a" - append
# "r" - Reading
# "r+" - read and write
# when you open a file remember to close

employee_file = open("employees.txt", "r")
print(employee_file.read())
employee_file.close()


# Module

# Classes

from Student import Student

student1 = Student("Jim", "Business", 3.1, False)
print(student1.gpa)

