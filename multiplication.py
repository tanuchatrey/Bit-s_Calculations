def binary_multiplication():
    # Taking binary numbers as input
    a = input("Enter first binary number: ")
    b = input("Enter second binary number: ")

    # Converting binary numbers into decimal
    num1 = int(a, 2)
    num2 = int(b, 2)

    # Multiplication
    result = num1 * num2

    # Converting result into binary
    binary_result = bin(result)[2:]

    print("First Binary Number:", a)
    print("Second Binary Number:", b)
    print("Multiplication Result:", binary_result)


# Function call
binary_multiplication()
