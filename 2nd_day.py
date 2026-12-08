# name = "khem"
# age = 25
# print(f"Hello {name}, you are {age} years old.")



# ask the user for two numbers
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

#calculate both their sum and product
sum = first_number + second_number
product = first_number * second_number

#use variables for input and output
print(f"The sum of {first_number} and {second_number} is: {sum}")
print(f"The product of {first_number} and {second_number} is: {product}")

#include useful comments and readable indentation
#handle string to number conversion 





#calculate the bmi of a person
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))

BMI = weight / (height ** 2)
print(f"Your BMI is: {BMI:.2f}")