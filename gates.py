import os

# =========================
# GLOBAL VARIABLES
# =========================
history = []  # lista de histórico

base_dir = os.path.dirname(__file__)
history_file_path = os.path.join(base_dir, "history", "history.txt")

# =========================
# LOGICAL GATE FUNCTIONS
# =========================
def AND(a, b):
    if a not in (0, 1) or b not in (0, 1):
        print("Error: Input must be 0 or 1")
        return None
    return 1 if a + b == 2 else 0

def XOR(a, b):
    if a not in (0, 1) or b not in (0, 1):
        print("Error: Input must be 0 or 1")
        return None
    return 1 if a + b == 1 else 0

def OR(a, b):
    if a not in (0, 1) or b not in (0, 1):
        print("Error: Input must be 0 or 1")
        return None
    return 1 if a + b >= 1 else 0

def NAND(a, b):
    if a not in (0, 1) or b not in (0, 1):
        print("Error: Input must be 0 or 1")
        return None
    return 0 if a + b == 2 else 1

def NOR(a, b):
    if a not in (0, 1) or b not in (0, 1):
        print("Error: Input must be 0 or 1")
        return None
    return 0 if a + b >= 1 else 1

def XNOR(a, b):
    if a not in (0, 1) or b not in (0, 1):
        print("Error: Input must be 0 or 1")
        return None
    return 1 if a + b in (0, 2) else 0

# =========================
# HISTORY FUNCTIONS
# =========================
def export_history(filename=history_file_path):
    """Salva todo o histórico atual no arquivo."""
    os.makedirs(os.path.dirname(filename), exist_ok=True)  # garante que a pasta exista
    with open(filename, "w") as f:  # 'w' sobrescreve, 'a' adiciona
        for item in history:
            f.write(item + "\n")

def load_history(filename=history_file_path):
    """Carrega o histórico do arquivo, retorna lista de strings."""
    try:
        with open(filename, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []

def add_history(key):
    """Adiciona uma entrada ao histórico e salva automaticamente."""
    history.append(key)
    export_history()

# =========================
# INICIALIZA HISTÓRICO DO ARQUIVO
# =========================
history = load_history()