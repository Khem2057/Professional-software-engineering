# print("hello, world!")
# print("one", "two", "three" )
# print("one", "two", "three", sep="|")
# print("Hello", end="!")

# name = input(" Enter your name ")
# age = int(input("Enter your age "))
# height = float(input("Enter your height in meters "))
# print("Your name is", name)
# print("Your age is", age)
# print("Your height is", height, "meters")


#calculate total price
# price = 20
# quantity = 5
# total_price = price * quantity
# print("Total price is:", total_price)



# total = (
#     20 * 2
#     + 30 * 3
#     + 40 * 4)

# print("Total is:", total)
# print("Monday", "Tuesday", "Wednesday")



test1 = int(input("Enter your first test score: "))
test2 = int(input("Enter your second test score: "))
test3 = int(input("Enter your third test score: "))

#convert the scores into float values
test1 = float(test1)    
test2 = float(test2)
test3 = float(test3)

#calculate the average score
average = (test1 + test2 + test3) / 3
print("Your average score is: {:.2f}".format(average))
