# print("Hello, Git")




# def print_highest_mark(marks):
#     print(max(marks))

# def highest_mark(marks):
#     return max(marks)

# marks = [78, 92, 85]

# print_highest_mark(marks) # Displays 92
# top = highest_mark(marks) # Stores 92 in top
# print(top + 5)




# name = "John Doe" 
# print(name.capitalize()) # Displays "John doe"
# print(name.find("Doe", 0, 8))
# print(name.lower()) # Displays "john doe"
# print(name.upper()) # Displays "JOHN DOE"
# print(name.startswith("John" , 4))
# print(name.split(" ")) # Displays ['John', 'Doe']
# name = "{name} is {age} years old."
# print(name.format(name = "Alice", age = 30)) # Displays "Alice is 30 years old."


def name_function():
    name = input("Enter your full name: ")
    find_space_index = name.find(" ")
    print("Space_index: ", find_space_index)

    first_name = name[:find_space_index]
    last_name = name[find_space_index + 1:]
    print("First Name: ", first_name)
    print("Last Name: ", last_name)
    print(f"Split name: {name.split(' ')}")
    print(f"Capitalized Name: {name.capitalize()}")
    name = "Hi, my name is {first_name} {last_name}."
    print(name.format(first_name = first_name, last_name = last_name))

name_function()
