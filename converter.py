
# Unit Converter using Python Functions

# Function 1: Kilometers to Miles
def km_to_miles(km):
    return km * 0.621371


# Function 2: Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * 2.20462


# Function 3: Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


# Function to accept valid number input
def get_number(message):
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Please enter a non-negative number.")
                continue

            return value

        except ValueError:
            print("That is not a number. Try again.")


# Main program
while True:

    print("\n=== Unit Converter ===")
    print("1) km to miles")
    print("2) kg to pounds")
    print("3) Celsius to Fahrenheit")
    print("0) Exit")

    choice = input("Choose: ").strip()

    if choice == "1":
        km = get_number("Distance in km: ")
        result = km_to_miles(km)
        print("{:.2f} km = {:.2f} miles".format(km, result))

    elif choice == "2":
        kg = get_number("Weight in kg: ")
        result = kg_to_pounds(kg)
        print("{:.2f} kg = {:.2f} pounds".format(kg, result))

    elif choice == "3":
        c = get_number("Temperature in Celsius: ")
        result = celsius_to_fahrenheit(c)
        print("{:.2f} °C = {:.2f} °F".format(c, result))

    elif choice == "0":
        print("Thank you for using Unit Converter!")
        break

    else:
        print("Invalid choice. Please select 0, 1, 2 or 3.")
