# -ATM-Menu-Driven-Banking-Simulation
# ATM Menu-Driven Banking Simulation
Name:V.Siva Sambhavi 
Roll number:N26V01A0389
section:05
## Project Description

The ATM Menu-Driven Banking Simulation is a Python program that simulates basic ATM banking operations.

The program displays a menu and allows users to perform banking operations repeatedly until they choose to exit.

It provides account balance inquiry, deposits, withdrawals, transaction history, and transaction summaries.

## Objectives

- Develop a menu-driven Python application.
- Perform deposit and withdrawal operations.
- Validate user input and account limits.
- Maintain transaction records.
- Calculate transaction totals.
- Apply conditional statements and loops.

## Features

1. **Balance Inquiry:** Displays the current account balance.
2. **Deposit Money:** Adds money to the account after validation.
3. **Withdraw Money:** Allows withdrawals if sufficient balance and account limits are satisfied.
4. **Transaction History:** Displays all successful deposits and withdrawals.
5. **Transaction Summary:** Calculates total deposits, total withdrawals, and the number of transactions.
6. **Exit:** Terminates the ATM program.

## Account Limits

| Description | Limit |
|---|---:|
| Initial account balance | Rs. 5,000 |
| Maximum deposit per transaction | Rs. 50,000 |
| Maximum withdrawal per transaction | Rs. 10,000 |
| Daily withdrawal limit | Rs. 20,000 |

These limits are example values and can be modified in the Python code.

## Technologies Used

- Python 3
- Variables and data types
- Operators
- Conditional statements
- While loop
- Functions
- Lists
- Tuples
- Exception handling

## How to Run

1. Install Python 3 on your computer.
2. Save the Python program as `atm_simulation.py`.
3. Open a terminal or command prompt.
4. Navigate to the folder containing the file.
5. Execute the following command:

```bash
python atm_simulation.py
```

## Sample Output

```text
WELCOME TO ATM

1. Balance Inquiry
2. Deposit Money
3. Withdraw Money
4. Transaction History
5. Transaction Summary
6. Exit

Enter your choice (1-6): 2

Enter deposit amount: Rs. 2000

Deposit successful!
Deposited: Rs. 2000.00
New Balance: Rs. 7000.00
```

## Validation

The program checks the following conditions:

- Deposit and withdrawal amounts must be positive.
- Deposits must not exceed the maximum deposit limit.
- Withdrawals must not exceed the per-transaction limit.
- Withdrawals must not exceed the daily withdrawal limit.
- Withdrawals must not exceed the available account balance.
- Invalid menu choices are rejected.
- Non-numeric amounts are handled using exception handling.

## Conclusion

This project demonstrates the implementation of a simple banking simulation using Python. It provides practical experience with menu-driven programming, functions, loops, conditional statements, lists, tuples, and input validation.

The project can be extended with PIN verification, multiple accounts, and file-based transaction storage.
