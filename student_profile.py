# 1. Receive user input
name = input("Enter your Name: ")
age = input("Enter your Age: ")
city = input("Enter your City: ")
college_name = input("Enter your College Name: ")
favorite_language = input("Enter your Favorite Programming Language: ")
height = input("Enter your Height (in meters): ")

# 2. Convert Data Types
age = int(age)
height = float(height)

# 3. Display the Information in a neat format
print("\n--- Student Profile ---")
print("Name:", name)
print("Age:", age)
print("City:", city)
print("College Name:", college_name)
print("Favorite Programming Language:", favorite_language)
print("Height (in meters):", height)

# 4. Display Data Types using type()
print("\n--- Data Types ---")
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of city:", type(city))
print("Type of college_name:", type(college_name))
print("Type of favorite_language:", type(favorite_language))
print("Type of height:", type(height))

# 5. Perform a Simple Calculation (Age after 5 years)
age_after_five_years = age + 5
print("\n--- Future Age ---")
print("Age after 5 years:", age_after_five_years)
