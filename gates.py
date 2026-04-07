import os
history = [] # This is the empty array
# FUNCTIONS
def AND(a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Input must be a number (int or float)")
            return None     
        if a + b == 2:
            return 1
        else:
            return 0
def XOR(a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Input must be a number (int or float)")
            return None     
        elif a + b == 1:
            return 1
        elif a + b == 2:
            return 0
        else:
            return 0
        # That's uses comparison, but it is not a logical operator, so it is not "Xor
def OR(a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Input must be a number (int or float)")
            return None     
        elif a + b >= 1:
            return 1
        else:
            return 0
def NAND(a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Input must be a number (int or float)")
            return None     
        elif a + b == 2:
            return 0
        else:
            return 1
def NOR(a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Input must be a number (int or float)")
            return None     
        elif a + b >= 1:
            return 0
        else:
            return 1
def XNOR(a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Input must be a number (int or float)")
            return None     
        elif a + b == 0 or a + b == 2:
            return 1
        else:
            return 0

# FUNCTIONS
base_dir = os.path.dirname(__file__)  # pega o diretório onde está o gates.py
history_file = os.path.join(base_dir, "history", "history.txt")

def export_history(filename=history_file):
    with open(filename, "a") as f:
        for item in history:
            f.write(item + "\n")

def load_history(filename=history_file):
    try:
        with open(filename, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []