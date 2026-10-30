### LESSON 1 
# get the data that user input 
name = input("What is your name?")
birth_year = input("Which year were you born?")

# input will always get string, we need to convert the data into integer then only can do subtraction 
birth_year = int(birth_year)

# calculate the age 
age = 2026 - birth_year

# print out the result 
print(name + ", You are " + str(age) + " years old in this year.")
