import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import math
import sys 
# 1. PRINTING PYTHON VERSION
print(sys.version)

# 2. Open the python interactive shell and do the following operations. The operands are 3 and 4
print ( 3+4 ) # addition(+)
print ( 3-4 ) # subtraction(-)
print ( 3*4 ) # multiplication(*)
print ( 3%4 ) # modulus(%)
print ( 3/4 ) # division(/)
print ( 3**4 ) # exponential(**)

# 3. Write strings on the python interactive shell. The strings are the following
my_name = "Isah"
print(my_name) #Your name
my_family_name = "Suleiman" 
print(my_family_name) #Your family name
my_country = "Nigeria"
print(my_country) #Your country
print("I am enjoying 30 days of python")

# 4. Check the data types of the following data:
print(type(10))
print(type(9.8))
print(type(3.14))
print(type(4 - 4j))
print(type(['Asabeneh']))
print(type(my_name))
print(type(my_family_name))
print(type(my_country))

# EXERCISE: LEVEL 3
# 1. Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.
# Number (Integer)
print(type(10))

# Number (Float)
print(type(9.8))

# Number (Complex)
print(type(4 - 4j))

# String
print(type("Hello, Python!"))

# Boolean
print(type(True))
print(type(False))

# List
print(type([1, 2, 3]))

# Tuple
print(type((1, 2, 3)))

# Set
print(type({1, 2, 3}))

# Dictionary
print(type({"name": "Isah", "age": 30}))

# 2. Find an Euclidean distance between (2, 3) and (10, 8)


x1, y1 = 2, 3
x2, y2 = 10, 8

distance = math.hypot(x2 - x1, y2 - y1)
print(f"The Euclidean distance between (2, 3) and (10, 8) is {distance}")