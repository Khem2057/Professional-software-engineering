# Ask the user to enter the project name, bug ID, and bug description.
project_name = input("Enter the project name: ")
bug_id = input("Enter the bug ID: ")
bug_description = input("Enter the bug description: ")

# Ask for the bug severity score (1–5). 
bug_severity = int(input("Enter the bug severity score (1–5): "))

# Ask for the estimated hours required to fix the bug. 
estimated_hours = input("Enter the estimated hours required to fix the bug: ")

# Ask for the developer's hourly rate. 
developer_hourly_rate = input("Enter the developer's hourly rate: ")

# Ask whether the bug is reproducible (yes or no). 
is_reproducible = input("Is the bug reproducible? (yes or no): ")
if is_reproducible.lower() == 'yes':
    is_reproducible = True
else:
    is_reproducible = False

# Calculate the estimated fixing cost. 
estimated_fixing_cost = float(estimated_hours) * float(developer_hourly_rate)

# Calculate testing time as 25% of the fixing hours. 
testing_time = float(estimated_hours) * 0.25

# Calculate the total estimated development time and cost, including testing. 
total_estimated_time = float(estimated_hours) + testing_time
total_estimated_cost = estimated_fixing_cost + (testing_time * float(developer_hourly_rate))

# Use comparison operators to determine whether: 
def bug_analysis(bug_severity, estimated_hours, total_estimated_cost, is_reproducible):

    # The bug is critical (severity ≥ 4). 
    if bug_severity >= 4:
        print("Yes, The bug is critical.")
    else:
        print("No, The bug is not critical.")

    # Fixing the bug requires more than 8 hours. 
    if estimated_hours > 8:
        print("Yes, Fixing the bug requires more than 8 hours.")
    else:
        print("No, Fixing the bug does not require more than 8 hours.")

    # Total estimated cost exceeds $1,000. 

    if total_estimated_cost > 1000:
        print("Yes, The total estimated cost exceeds $1,000.")
    else:
        print("No, The total estimated cost does not exceed $1,000.")

    # The bug requires urgent attention (critical and reproducible). 
    requires_urgent_attention = (bug_severity >= 4) and is_reproducible
    if requires_urgent_attention is True:
        print("Yes, The bug requires urgent attention.")
    else:
        print("No, The bug does not require urgent attention.")


# Display a formatted bug report using f-strings. 
print("\nBug Report: \n")
print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")
print(f"Bug Severity Score: {bug_severity}")
print(f"Estimated Hours to Fix: {estimated_hours}")
print(f"Developer Hourly Rate: ${developer_hourly_rate}")
print(f"Estimated Fixing Cost: ${estimated_fixing_cost:.2f}")
print(f"Testing Time (25% of Fixing Hours): {testing_time:.2f} hours")
print(f"Total Estimated Development Time (including testing): {total_estimated_time:.2f} hours")
print(f"Total Estimated Cost (including testing): ${total_estimated_cost:.2f}")

print("\nBug Analysis: \n")
bug_analysis(bug_severity, float(estimated_hours), total_estimated_cost, is_reproducible)

