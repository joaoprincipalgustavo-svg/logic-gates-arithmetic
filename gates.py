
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