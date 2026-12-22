# Expense register

## Purpose of the program

The Expense Register is a simple Python application that allows users to record, view, and manage expenses.

The application stores expenses as positive whole cents (integers) to avoid floating-point rounding errors. Data is saved to a file so that expenses remain available after restarting the program.

## Requirements and acceptance criteria

1. **Add expenses:** Users can add expenses using positive whole cents.
   - Example: Adding 100 cents and 250 cents results in a total of 350 cents.

2. **Display expenses:** Users can view their recorded expenses and their total.

3. **Persistent data:** Expenses are saved to a file and remain available after restarting the application.

4. **Input validation:** The application rejects invalid amounts, including zero, negative values, and non-integer inputs.

5. **Menu navigation:** The menu continues running until the user chooses to exit.
   - An unknown menu option displays an error message without terminating the program.

6. **Testing:** Automated tests verify expense calculations, input validation, menu behaviour, and data persistence.

## Increment plan

| ID | Increment | Expected result | Evidence |
|---|---|---|---|
| P01 | Requirements | Requirements and acceptance criteria documented. | README.md |
| P02 | Menu | A working menu allows users to navigate the application. | Manual menu tests |
| P03 | Persistence | Expenses can be saved and loaded from a file. | Save/load tests |
| P04 | Validation | Invalid inputs are rejected appropriately. | Validation tests |
| P05 | Integration and testing | All components work together correctly. | Automated test results |
| P06 | Handover | Application and documentation are ready for use. | Final README and project review |

## How to run

1. Make sure Python 3 is installed.
2. Open a terminal in the project directory.
3. Run the application:

```bash
python main.py
```

4. Follow the menu instructions to manage expenses.

## Tests

Run the automated tests using:

```bash
python -m unittest discover -s tests
```

The tests should verify:

- Adding expenses and calculating totals.
- Rejecting zero, negative, and non-integer amounts.
- Handling unknown menu options without terminating.
- Saving and restoring expenses correctly.
- Preserving existing data after restarting the application.

Tests must use separate temporary files or demonstration data to avoid overwriting real expense records.

**Note:** Acceptance criteria describe expected behaviour. Their presence in this document does not mean the application has already passed the tests.
