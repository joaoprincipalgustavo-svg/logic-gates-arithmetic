## Description

This project is a binary logic interpreter that treats inputs (a, b) as binary values (0 or 1) and performs logical operations using arithmetic comparisons instead of built-in logical operators.

The core idea is that logical gates can be represented through mathematical relationships between binary numbers. For example, in an AND gate, only the combination (1, 1) returns 1, which can be expressed using arithmetic conditions based on the sum of the inputs.

## Features

* Interactive command-line interface
* Support for basic logic gates:

  * AND
  * OR
  * XOR
  * NAND
  * NOR
  * XNOR
* Truth table generator for all gates
* Input validation system
* History tracking system (stored in `history.txt`)
* Arithmetic-based logic implementation (no direct logical operators)

## How It Works

The program prompts the user to:

1. Choose a logic gate
2. Enter two binary values (0 or 1)

The result is computed using arithmetic relationships instead of logical operators.

### Example (AND gate logic)

Binary logic:
1 AND 1 = 1
1 AND 0 = 0
0 AND 1 = 0
0 AND 0 = 0

Arithmetic interpretation:
a + b = 2 → return 1
a + b = 1 → return 0
a + b = 0 → return 0

This same concept is extended to all other gates.

## Project Structure

logical-gates/
│
├── main.py
├── gates.py
├── history.txt
├── README.md
├── LICENSE
└── .gitignore

* **main.py** → Handles user interaction, menu system, and program flow
* **gates.py** → Contains logic gate implementations and history functions
* **history.txt** → Stores previously executed operations
* **README.md** → Project documentation
* **LICENSE** → Project license
* **.gitignore** → Files ignored by Git

## How to Run

Make sure you have Python installed, then run:

```bash
python main.py
```

Follow the instructions in the terminal.

## Future Improvements

* NAND-only mode (implement all gates using NAND)
* Digital circuit simulation
* Graphical interface (GUI)
* Binary arithmetic operations
* Half Adder and Full Adder implementation
* Performance and structure improvements

## Purpose of the Project

This project is a learning-oriented prototype and marks my first steps in publishing projects on GitHub.

It explores the relationship between:

* Mathematics
* Logic
* Programming

while also practicing code organization, version control, and software design.

## Author

João Gustavo Sant'Anna Guilherme
2026

## License

This project is licensed under the MIT License.
