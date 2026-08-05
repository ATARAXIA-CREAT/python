"""
variables  in full
RULES:
1. variable names must start with a letter or an underscore(_)
2. variable names cannot start with a number or special character except underscore
3. variable names can only contain alpha-numeric characters and underscores
4. variable names are case-sensitive
5. can not be  apython keywords (e.g class,  for, import, def)
no spce or hyphen aloowed in your variable name

NAMNG CONVERSION
1. snake_case : use of underscore to separate  the wordds e.g 

laptop_model = "hp"
first_laptop_model = "hp"

2. PascalCasing : all words are together except that each word beggins with uppercase
LaptopModel = "hp"
FirstLaptopModel = "hp"

3. camelCasing: All the words are together aswell , the first lettr starts with a small letter while the  rest begins with capital letter

4. lowerecasing : all words are together in lowercasing 
laptopmodel = "hp"
firstlaptopmodel
------------------------------------------------------------------------------------------------------
MULTIPLE ASSIGNMENT
Python let you assign several variables in a single line
Either different values to different variables , or same value to several variables at once
examples are:
name, age, course, area_of_residence = "eniola",30,"data science","iwo road"
one value to multiple variables
E.G 
x, y, z = 25

name course and level and p=ython usin both concatenation 



data types
 a data tells pyhton how to interprete value and what operationsn are valid on it. today: strings, number
 #strings are texts wrapped  in quotes 
 field = "data science"
 print(field)

 
 comxe
  boolean value: true or faalse values.........internally 1 & 0.
  mostly produced by conditional statements





type conversation

"""


name, age, course, area_of_residence = "eniola",30,"data science","iwo road"
print(name,age)


#CLASS WORK
my_name = "Marvellous"
my_course = "data science"
my_level ="level 1"
_class = "python"

#using f'strings
print(f"my name is {my_name}, im studying {my_course} at sqi and presently in my second semester of {my_level}, learning {_class} ")
#using the + string
print(" my name is " + my_name + " im studying " +my_course + "at sqi and presently in my second semester of " +my_level + "learning")

field = "data science"
print(field)
print(type(field))
level = 100
print()

#boolean 
value = True
print(value)
print(type(value))
print(10 > 3)


#assignemnt
#read about type conversions ... the different types and how they are been used
#you must show codes on them

exercise
