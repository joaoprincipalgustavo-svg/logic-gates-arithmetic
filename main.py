# Imports
import time
import json
import gates
# Imports

# Global variables $ Dictionary for the gates
from gates import XOR, AND, OR, NAND, NOR, XNOR, export_history, load_history # Variable names for the functions
from gates import history # Variable name for the history array
gate_dict = {
    '1': 'XOR',
    '2': 'AND',
    '3': 'OR',
    '4': 'NAND',
    '5': 'NOR',
    '6': 'XNOR'
}
gate_functions = {
    'XOR': XOR,
    'AND': AND,
    'OR': OR,
    'NAND': NAND,
    'NOR': NOR,
    'XNOR': XNOR
}
# Global variables $ Dictionary for the gates

# Apresentation 

print("Welcome to the logical gates function! This function will take two binary digits (0 or 1) and return their result.")
time.sleep(1)
def nand_mode():
    pass
def run_truth_table():
    print("\nWhat logical gate do you want to see the truth table for?")
    for key, value in gate_dict.items():
        print(f"Gate is {value} for ({key})") # Xor for 1...

    while True:
        choice = input("Enter the number corresponding to the logical gate you want to see the truth table for: ")
        if choice not in gate_dict:
            print("Error: Input must be 1 or 2 or 3 or 4 or 5 or 6")
        else:
            gate = gate_dict[choice]
            break
        print("invalid input, please try again.")

    inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]

    print(f"\nA B | {gate}")
    print("-" * 10)


    for a, b in inputs:
        result = gate_functions[gate](a, b)
        print(f"{a} {b} | {result}")

    print() # This is just to add a new line after the truth table
def run_gates():
    print("Please select a logical gate:")
    for key, value in gate_dict.items(): # key, value are in specific order based on dict
        print(f"{value} ({key})") # Detail: value = xor.../key = 1...

    # Apresentation

    # Defines the choise as a var, and parameterize with the gates

    while True:  # This is a infinite loop, it will keep asking for input until the user gives a valid input
        choice = input("Enter the number corresponding to the logical gate you want to use: ")
        if choice not in gate_dict:
            print("Error: Input must be 1 or 2 or 3 or 4 or 5 or 6")
        else:
            gate = gate_dict[choice]  # This gets the name of the gate from the dictionary
            # in the format 1 => XOR, 2 => AND, 3 => OR, 4 => NAND, 5 => NOR, 6 => XNOR
            # Basicly its a translation from the number to the name of the gate, and then we can use the name of the gate to get the function from the gate_functions dictionary
            break

    # Inputs
    while True:
        try:
            a = int(input("Enter the first binary digit (0 or 1): "))
            if a not in (0, 1):
                print("Error: The first input must be a binary digit (0 or 1). Please try again.")
            else:
                break
        except ValueError:
            print("Error: The first input must be a binary digit (0 or 1). Please try again.")

    while True:
        try:
            b = int(input("Enter the second binary digit (0 or 1): "))
            if b not in (0, 1):
                print("Error: The second input must be a binary digit (0 or 1). Please try again.")
            else:
                break
        except ValueError:
            print("Error: The second input must be a binary digit (0 or 1). Please try again.")
    # Inputs
    # (I seperated a and b into two loops, that's make the code more secure)

    # Choices checks
    result = gate_functions[gate](a, b)
    print(f"the result of {gate}({a}, {b}) is: {result}")  # This gets the function of the gate from the dictionary and applies it to a and b
    # Choices checks

    print(f"\nThe result of {gate}({a}, {b}) is : {result}")

    # History section
    key = f"{gate}{a}{b}"  # key é string
    # Adicionar ao histórico e salvar
    gates.history_add(key)   # adiciona a chave ao array
    gates.export_history()   # escreve no arquivo history/history.txt

    print("\nHistory of generated keys")  # /n Acumula as linhas em várias keys
    for i, k in enumerate(load_history(), 1):  # enumarete acumula as strings "keys"
        print(f"{i}: {k}") # /n Acumula as linhas em várias keys

    print()
    # History section

while True:
    print("\n=== MENU ===")
    print("1 - Use logical gate")
    print("2 - Truth table")
    print("3 - NAND mode")
    print("0 - Exit")

    option = input("Choose an option: ")

    if option == "1":
        run_gates()
    elif option == "2":
        run_truth_table()
    elif option == "3":
        nand_mode()
    elif option == "0":
        print("Thank you for using the logical gates function! Goodbye!")
        break
    else:
        print("Invalid option.")

    input("\nPress Enter to return to menu...")
