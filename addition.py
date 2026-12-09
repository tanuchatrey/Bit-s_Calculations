def binary_addition(bin1, bin2):
    # Convert binary numbers into decimal
    num1 = int(bin1, 2)
    num2 = int(bin2, 2)

    # Add both numbers
    result = num1 + num2

    # Convert result back into binary
    return bin(result)[2:]


# Main program
a = input("Enter first binary number: ")
b = input("Enter second binary number: ")

if all(bit in "01" for bit in a) and all(bit in "01" for bit in b):
    print("Binary Addition:", binary_addition(a, b))
else:
    print("Invalid binary number!")
