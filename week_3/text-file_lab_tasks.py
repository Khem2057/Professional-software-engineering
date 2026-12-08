# Step 1: Read the text file
with open("fairy_tales.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()


# Step 2: Print the first five lines
print("First five lines:")

for line in lines[:5]:
    print(line.rstrip())


# Step 3: Count lines containing the word "fairy" (case-insensitive)
count = 0

for line in lines:
    if "fairy" in line.lower():
        count += 1

print("\nNumber of lines containing 'fairy':", count)


# Step 4: Write the count to summary.txt
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(f"Number of lines containing 'fairy': {count}\n")

print("\nCount successfully written to summary.txt")


