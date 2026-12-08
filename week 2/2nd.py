# name = "Isabel"
# height = 2.445666
# s = "Name: {0}, height: {1:.2f}".format(name, height)
# print(s)




# Temperature Converter

temperature = input("Enter temperature (e.g., F51 or C11): ")

# Check input format
if len(temperature) < 2:
    print("Invalid input. Please enter the temperature with the correct 'C' or F' prefix.")

else:
    prefix = temperature[0]
    value = temperature[1:]

    # Validate prefix and numeric value
    if prefix not in ['F', 'C'] or not value.replace('.', '', 1).isdigit():
        print("Invalid input. Please enter the temperature with the correct 'C' or F' prefix.")

    else:
        value = float(value)

        # Fahrenheit to Celsius
        if prefix == 'F':
            celsius = (value - 32) * 5 / 9
            print(f"{temperature} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")

        # Celsius to Fahrenheit
        elif prefix == 'C':
            fahrenheit = (value * 9 / 5) + 32
            print(f"{temperature} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")
