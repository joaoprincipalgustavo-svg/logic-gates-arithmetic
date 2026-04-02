## Description
This project is a simple binary interpreter that treats inputs (a, b) as binary values (0 or 1) and performs logical operations using arithmetic comparisons instead of built-in logical operators.

The main idea of this project is that logical gates can be represented using arithmetic relationships between binary numbers. For example, in an AND gate, only the combination 1 and 1 returns 1. This can be represented mathematically using the sum of the inputs.

## How It Works
The program asks the user to input two binary digits (0 or 1) and then select a logic gate operation.  
The logic gates implemented in this project are:

- AND
- OR
- XOR
- NAND
- NOR
- XNOR

Instead of using logical operators, the program uses arithmetic comparisons based on the sum of the inputs.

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


This same idea is extended to other logic gates.

## Purpose of the Project
This project is a prototype and also serves as my introduction to publishing projects on GitHub.  
The goal is not only to simulate logic gates, but also to explore the relationship between mathematics, logic, and programming.

This project was created for learning purposes and to explore how logical operations can be implemented using arithmetic comparisons.

## Project Structure

logical-gates/
│
├── main.py
├── gates.py
├── README.md
├── LICENSE
└── .gitignore


- **main.py** → User interaction, inputs, and program flow
- **gates.py** → Logic gate functions
- **README.md** → Project documentation
- **LICENSE** → Project license
- **.gitignore** → Files ignored by Git

## How to Run
Make sure you have Python installed, then run:


python main.py


Follow the instructions in the terminal.

## Future Improvements
Planned improvements for this project:

- Truth table generator
- Implement logic gates using only NAND gates
- Digital circuit simulation
- Graphical interface
- Binary arithmetic operations
- Half Adder and Full Adder implementation
- A while True loop for continuous operation

## Author
João Gustavo Sant'Anna Guilherme
2026

## License
This project is licensed under the MIT License.