# ========================
# main.py corrigido
# ========================

import time
import gates  # importa o módulo completo

# importa as funções lógicas e add_history
from gates import XOR, AND, OR, NAND, NOR, XNOR, load_history, add_history

# Dicionários das portas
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

print("Welcome to the logical gates function! This function will take two binary digits (0 or 1) and return their result.")
time.sleep(1)

def nand_mode():
    pass  # você pode implementar depois

def run_truth_table():
    print("\nWhat logical gate do you want to see the truth table for?")
    for key, value in gate_dict.items():
        print(f"Gate is {value} for ({key})")

    while True:
        choice = input("Enter the number corresponding to the logical gate: ")
        if choice in gate_dict:
            gate = gate_dict[choice]
            break
        print("Invalid input, please try again.")

    inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    print(f"\nA B | {gate}")
    print("-" * 10)
    for a, b in inputs:
        result = gate_functions[gate](a, b)
        print(f"{a} {b} | {result}")
    print()

def run_gates():
    print("Please select a logical gate:")
    for key, value in gate_dict.items():
        print(f"{value} ({key})")

    while True:
        choice = input("Enter the number corresponding to the logical gate: ")
        if choice in gate_dict:
            gate = gate_dict[choice]
            break
        print("Invalid input, please try again.")

    # Inputs
    while True:
        try:
            a = int(input("Enter the first binary digit (0 or 1): "))
            if a in (0, 1):
                break
            print("Error: must be 0 or 1.")
        except ValueError:
            print("Error: must be a number 0 or 1.")

    while True:
        try:
            b = int(input("Enter the second binary digit (0 or 1): "))
            if b in (0, 1):
                break
            print("Error: must be 0 or 1.")
        except ValueError:
            print("Error: must be a number 0 or 1.")

    # Resultado
    result = gate_functions[gate](a, b)
    print(f"\nThe result of {gate}({a}, {b}) is: {result}")

    # Histórico
    key = f"{gate}{a}{b}"  # ex: XOR01
    add_history(key)        # adiciona e salva
    print("\nHistory of generated keys:")
    for i, k in enumerate(load_history(), 1):
        print(f"{i}: {k}")
    print()

# ========================
# MENU
# ========================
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