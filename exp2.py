import numpy as np

n = int(input("Enter number of elements: "))

a = []
b = []

print("Enter elements of first array:")
for i in range(n):
    a.append(int(input()))

print("Enter elements of second array:")
for i in range(n):
    b.append(int(input()))

a = np.array(a)
b = np.array(b)

print("Addition =", np.add(a, b))
print("Subtraction =", np.subtract(a, b))
print("Multiplication =", np.multiply(a, b))
print("Division =", np.divide(a, b))
print("Exponentiation =", np.power(a, b))
print("Modulus =", np.mod(a, b))