# ==========================================
# PROJECT 01: INTERACTIVE CALCULATOR
# AND UNIT CONVERTER
# ==========================================

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "celsius_scale": 9 / 5,
    "celsius_offset": 32
}


# Function to read a valid number
def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Function for addition
def add(a, b):
    return a + b


# Function for subtraction
def subtract(a, b):
    return a - b


# Function for multiplication
def multiply(a, b):
    return a * b


# Function for division
def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b


# Function to convert kilometers to miles
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


# Function to convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (
        celsius * CONVERSION_FACTORS["celsius_scale"]
        + CONVERSION_FACTORS["celsius_offset"]
    )


# Function to convert kilograms to pounds
def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Function to display unit converter menu
def unit_converter():
    while True:
        print("\n====== UNIT CONVERTER ======")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            result = km_to_miles(km)
            print("Miles:", round(result, 2))

        elif choice == "2":
            celsius = read_number("Enter temperature in Celsius: ")
            result = celsius_to_fahrenheit(celsius)
            print("Fahrenheit:", round(result, 2))

        elif choice == "3":
            kg = read_number("Enter weight in kilograms: ")
            result = kg_to_pounds(kg)
            print("Pounds:", round(result, 2))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


# Main menu function
def main():
    while True:
        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice in ["1", "2", "3", "4"]:
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)
                print("Result:", result)

            elif choice == "2":
                result = subtract(num1, num2)
                print("Result:", result)

            elif choice == "3":
                result = multiply(num1, num2)
                print("Result:", result)

            elif choice == "4":
                result = divide(num1, num2)
                print("Result:", result)

        elif choice == "5":
            unit_converter()

        elif choice == "6":
            print("\nThank you for using the calculator!")
            print("Program closed successfully.")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()