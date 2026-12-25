from numbers_parser import parse_number, read_vector
from vectors import add_vectors, scalar_multiply, subtract_vectors

print("1. Vector addition")
print("2. Vector subtraction")
print("3. Scalar multiplication")

operation = input("Select an operation: ")

a = read_vector()

if operation == "1":
    b = read_vector()
    print(add_vectors(a, b))

elif operation == "2":
    b = read_vector()
    print(subtract_vectors(a, b))

elif operation == "3":
    k = parse_number(input("Enter a scalar: "))
    print(scalar_multiply(a, k))

else:
    print("Invalid operation")
