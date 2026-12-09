def binary_subtraction(bin1, bin2):
    # Convert binary numbers into decimal
    num1 = int(bin1, 2)
    num2 = int(bin2, 2)

    # Check whether subtraction is possible
    if num1 < num2:
        return "First number must be greater than or equal to second number"

    # Perform subtraction
    result = num1 - num2

    # Convert result into binary
    return bin(result)[2:]


# Main program
a = input("Enter first binary number: ")
b = input("Enter second binary number: ")

if (a and b and
    all(bit in "01" for bit in a) and
    all(bit in "01" for bit in b)):

    print("Binary Subtraction:", binary_subtraction(a, b))
else:
    print("Invalid binary number!")
