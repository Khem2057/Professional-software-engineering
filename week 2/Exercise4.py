# Exercise 4: Expense Tracker
# Objective:

# Create a program to help users manage and analyze their personal expenses by categories over a month.
# Refined Requirements
# 1. Predefined Categories: The program should have predefined categories:
# - Food
# - Utilities
# - Entertainment
# - Transportation
# - Healthcare
# 2. Adding Expenses: The user can add expenses by specifying a category and an amount.

# 3. Total Expenses by Category: The user can request the total expenses for a specific category.

# 4. Average Expenses: The user can request the average expense for each category.

# 5. Category Validation: The program should prevent the user from entering expenses into undefined categories.
# Features to Use
# 1. Dictionary: Use predefined categories as keys, and the values as lists that store expenses.

# 2. Functions for:
# - Adding expenses to categories.
# - Calculating total expenses for a specific category.
# - Calculating total and average expenses for all categories.
# 3. Input Validation: Ensure correct category usage.

# 4. Exception Handling: Handle invalid inputs (e.g., non-numeric expense amounts).




# Predefined expense categories
expenses = {
    "Food": [],
    "Utilities": [],
    "Entertainment": [],
    "Transportation": [],
    "Healthcare": []
}


# Function to add expenses
def add_expense(category, amount):

    if category in expenses:
        expenses[category].append(amount)
        print("Expense added successfully.")
    else:
        print("Invalid category.")


# Function to calculate total for a category
def category_total(category):

    if category in expenses:
        total = sum(expenses[category])
        print("Total expense for", category, ":", total)
    else:
        print("Invalid category.")


# Function to calculate total and average for all categories
def calculate_expenses():

    for category, amounts in expenses.items():

        total = sum(amounts)

        if len(amounts) > 0:
            average = total / len(amounts)
        else:
            average = 0

        print("\nCategory:", category)
        print("Total:", total)
        print("Average:", average)


# Main program
while True:

    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. Total Expense of Category ")
    print("3. Total and Average of All Categories")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        valid_categories = ["Food", "Utilities", "Entertainment", "Transportation", "Healthcare"]
        print("Valid categories:", ", ".join(valid_categories))
        category = input("Enter category: ").strip().title()

        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                if category in valid_categories:
                    add_expense(category, amount)
                else:
                    print("Invalid category.")

        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == "2":

        category = input("Enter category: ").strip().title()

        category_total(category)

    elif choice == "3":

        calculate_expenses()

    elif choice == "4":

        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")
