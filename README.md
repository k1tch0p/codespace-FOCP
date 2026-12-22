# Calculator Program
This repository contains a simple menu-based calculator written in Python.
The final program is located at [`06-final-project/main.py`](06-final-project/main.py).
## Requirements
- Python 3
No external libraries or packages are required.
## Running the Program
From the root of the repository, run:
```bash
python3 06-final-project/main.py
```
The program prints a menu and waits for an option. Enter `1`, `2`, `3`, `4`,
or `0`, then follow the prompts.
## Features
- Add two numbers
- Subtract two numbers
- Multiply two numbers
- Divide two numbers
- Display a message when division by zero is attempted
- Repeat the menu until the user enters `0` to exit
- Report unknown menu options

## Limitations
- The program assumes menu choices are entered in a readable integer format.
  A non-integer menu choice may cause the program to stop with an error.
- The program assumes numbers are entered in a format accepted by `float`,
  such as `10`, `-3.5`, or `0.25`.
- Invalid numeric input will stop the program with an error.
- Floating-point results may be displayed with decimal places.
- The program does not save calculations or provide a history.

## Tests
### Addition
Choose `1` and enter `10` and `5`:
```text
Choose an option: 1
Enter the first number : 10
Enter the second number : 5
15.0
```
### Subtraction
Choose `2` and enter `10` and `3`:
```text
Choose an option: 2
Enter the first number : 10
Enter the second number : 3
7.0
```
### Multiplication
Choose `3` and enter `4` and `2.5`:
```text
Choose an option: 3
Enter the first number : 4
Enter the second number : 2.5
10.0
```
### Division
Choose `4` and enter `9` and `2`:
```text
Choose an option: 4
Enter the first number : 9
Enter the second number : 2
4.5
```
### Division by Zero
Choose `4` and enter `9` and `0`:
```text
Choose an option: 4
Enter the first number : 9
Enter the second number : 0
Division not possible by zero.
```
### Unknown Option and Exit
Enter an option outside `0` to `4` to see `Unknown option`. Enter `0` to stop:
```text
Choose an option: 7
Unknown option
Choose an option: 0
Goodbye!
```