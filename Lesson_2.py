name = input("What is your name?")
birth_year = input("Which year you are born?")

birth_year = int(birth_year)

age = 2026 - birth_year

# the comparison of the age 
if age >= 18 and age <= 25:
    print(f"{name}, you are a young adult")
elif age >= 18:
    print(f"{name}, you are an adult")
else:
    print(f"{name}, you are a minor")
