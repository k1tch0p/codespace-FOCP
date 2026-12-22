# Expense Register

## Purpose

The Expense Register is a Python command-line application for recording and calculating expenses.

It allows users to:
- Add expenses.
- Display the total expenses.
- Save expenses to a file.
- Restore saved expenses after restarting.
- Reject invalid amounts without stopping the application.

## Requirements

- Python 3.
- A terminal or command-line environment.
- No external Python packages required.

## Run

Start from the root of the `learn-python` repository.

Run the application:

```bash
cd 19-final-project
python3 main.py
```

## Data format

Expenses are stored in `expenses.txt`.

- Each expense is represented by a positive integer.
- The unit is cents.
- Each amount occupies a separate line.
- Data is saved after every valid addition.
- Existing expenses are loaded when the application starts.

Example:

```text
100
250
50
```

Total: 400 cents.

The real expense file is excluded from Git using `.gitignore`.

## Tests

Run the automated tests from the project directory:

```bash
python3 test_main.py
```

The tests cover:

- Invalid text input.
- Zero and negative amounts.
- Valid positive amounts.
- Total calculation for empty and populated lists.
- Saving and loading expense records.
- Persistence using a separate test data file.

Expected successful output:

```text
All tests passed!
```

Manual tests include:

- Adding expenses.
- Displaying the total.
- Entering unknown menu options.
- Rejecting invalid amounts.
- Restarting the application and checking persistence.

Test data is kept separate from real expense records.

## Limitations

- The application currently uses a command-line interface.
- Expenses are stored as amounts in cents without categories or dates.
- There is no expense editing or deletion feature.
- The application does not provide a graphical interface.
- Corrupted data files are not automatically repaired; the application stops to protect existing data.

## Increment plan

| ID | Increment | Result |
|---|---|---|
| P01 | Requirements | Defined project purpose and acceptance criteria. |
| P02 | Menu | Implemented the interactive menu and expense calculations. |
| P03 | Persistence | Added saving and loading of expenses. |
| P04 | Validation | Added positive integer amount validation and error handling. |
| P05 | Integration and tests | Added automated tests and checked application behaviour. |
| P06 | Documentation and handover | Completed project documentation and prepared the final version. |

## Commit history

Add the actual Git commit addresses for each completed increment:

- P01 – Requirements: `[Insert commit address]`
- P02 – Menu: `[Insert commit address]`
- P03 – Persistence: `[Insert commit address]`
- P04 – Validation: `[Insert commit address]`
- P05 – Integration and tests: `[Insert commit address]`
- P06 – Documentation and handover: `[Insert commit address]`

## Project structure

```text
19-final-project/
├── README.md
├── main.py
├── test_main.py
└── test_data/
    └── test_expenses.txt
```

## Conclusion

The Expense Register provides a simple way to record and calculate expenses using Python.

The project demonstrates functions, lists, input validation, file handling, automated testing and documentation through six incremental development stages.