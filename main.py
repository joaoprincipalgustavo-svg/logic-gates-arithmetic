# stuff
import time
import gates
from gates import XOR, AND, OR, NAND, NOR, XNOR

print("Welcome to the logical gates function! This function will take two binary digits (0 or 1) and return their result.")
time.sleep(1)
print("Please select a logical gate:")
print("1. XOR")
print("2. AND")
print("3. OR")
print("4. NAND")
print("5. NOR")
print("6. XNOR")
choice = input("Enter your choice (1 or 2 or 3 or 4 or 5 or 6): ")
# stuff

# INPUTS
a = int(input("Enter first binary digit (0 or 1): "))
b = int(input("Enter second binary digit (0 or 1): "))
# INPUTS

if choice == '1':
    print(f"The XOR of {a} and {b} is: {XOR(a, b)}")

if choice == '2':
   print(f"The AND of {a} and {b} is: {AND(a, b)}")

if choice == '3':
   print(f"The OR of {a} and {b} is: {OR(a, b)}")

if choice == '4':
   print(f"The NAND of {a} and {b} is: {NAND(a, b)}")

if choice == '5':
   print(f"The NOR of {a} and {b} is: {NOR(a, b)}")

if choice == '6':
   print(f"The XNOR of {a} and {b} is: {XNOR(a, b)}")
