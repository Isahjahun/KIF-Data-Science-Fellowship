import math
import random
import statistics
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Day 2: 30 Days of python programming

First_name = "Isah"                         #First_name
Last_name = "Suleiman"                      #Last_name
Full_name = First_name + " " + Last_name    #Full_name
country = "Nigeria"     #country
city = "Jigawa"         #city
age = 30                #age 
year = 2026             #year
is_married = False     #is_married
is_true = True          #is_true
is_light_on = False     #is_light_on
Full_name, country, city, age, year, = "Isah Suleiman", "Nigeria", "Jigawa", 30, 2026
print("Full_name:", Full_name, "Country:", country, "City:", city, "Age:", age, "Year:", year)

#Check the data type of all your variables using type() built-in function
print(type(First_name))
print(type(Last_name))
print(type(Full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

#Using the len() built-in function, find the length of your first name
print(len(First_name))

#Compare the length of your first name and your last name
print(len(First_name) == len(Last_name))

#Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

# Add num_one and num_two and assign the value to a variable total
total = num_one + num_two
print("Total:", total)

# Subtract num_two from num_one and assign the value to a variable diff
diff = num_one - num_two
print("Difference:", diff)

#Multiply num_two and num_one and assign the value to a variable product
product = num_two * num_one
print("Product:", product)

#Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two
print("Division:", division)

#Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_two % num_one
print("Remainder:", remainder)

#Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two
print("Exponent:", exp)
#Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two
print("Floor Division:", floor_division)

#The radius of a circle is 30 meters.
radius = 30
#Calculate the area of a circle and assign the value to a variable name of area_of_circle
area_of_circle = 3.14 * radius ** 2
print("Area of Circle:", area_of_circle)

#Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
circum_of_circle = 2 * 3.14 * radius
print("Circumference of Circle:", circum_of_circle)

#Take radius as user input and calculate the area.
User_input = radius
print("User Input:", User_input)
area_of_circle = 3.14 * User_input ** 2
print("Area of Circle:", area_of_circle)

#Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names

first_name = input("your first_name:")
last_name = input("your last_name:")
country = input("your country:")
age = int(input("your age:"))
print(first_name, last_name, country, age)

#Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords

help('keywords')
print("hello, ")
print("there!")