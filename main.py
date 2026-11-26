
# ATM Menu-Driven Banking Simulation
# ----------------------------------

# Account details
balance = 5000.00
transactions = []

# ATM limits
MAX_WITHDRAWAL_PER_TRANSACTION = 10000
DAILY_WITHDRAWAL_LIMIT = 20000
MAX_DEPOSIT_PER_TRANSACTION = 50000

daily_withdrawal = 0


def check_balance():
    """Display the current account balance."""
    print("\nCurrent Balance: Rs.", format(balance, ".2f"))


def deposit():
    """Deposit money into the account."""
    global balance

    try:
        amount = float(input("Enter deposit amount: Rs. "))

        if amount <= 0:
            print("Error: Deposit amount must be positive.")

        elif amount > MAX_DEPOSIT_PER_TRANSACTION:
            print("Error: Maximum deposit per transaction is Rs.",
                  MAX_DEPOSIT_PER_TRANSACTION)

        else:
            balance += amount
            transactions.append(("Deposit", amount))

            print("Deposit successful!")
            print("Deposited: Rs.", format(amount, ".2f"))
            print("New Balance: Rs.", format(balance, ".2f"))

    except ValueError:
        print("Error: Please enter a valid numeric amount.")


def withdraw():
    """Withdraw money from the account."""
    global balance, daily_withdrawal

    try:
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")

        elif amount > MAX_WITHDRAWAL_PER_TRANSACTION:
            print("Error: Maximum withdrawal per transaction is Rs.",
                  MAX_WITHDRAWAL_PER_TRANSACTION)

        elif daily_withdrawal + amount > DAILY_WITHDRAWAL_LIMIT:
            remaining = DAILY_WITHDRAWAL_LIMIT - daily_withdrawal
            print("Error: Daily withdrawal limit exceeded.")
            print("Remaining daily limit: Rs.", format(remaining, ".2f"))

        elif amount > balance:
            print("Error: Insufficient account balance.")

        else:
            balance -= amount
            daily_withdrawal += amount
            transactions.append(("Withdrawal", amount))

            print("Please collect your cash.")
            print("Withdrawn: Rs.", format(amount, ".2f"))
            print("Remaining Balance: Rs.", format(balance, ".2f"))

    except ValueError:
        print("Error: Please enter a valid numeric amount.")


def transaction_history():
    """Display all successful transactions."""
    print("\n---------- Transaction History ----------")

    if len(transactions) == 0:
        print("No transactions have been made.")
    else:
        for i in range(len(transactions)):
            transaction_type, amount = transactions[i]

            print(i + 1, ".", transaction_type,
                  "- Rs.", format(amount, ".2f"))


def transaction_summary():
    """Display transaction totals and account summary."""
    total_deposits = 0
    total_withdrawals = 0

    for transaction_type, amount in transactions:
        if transaction_type == "Deposit":
            total_deposits += amount
        elif transaction_type == "Withdrawal":
            total_withdrawals += amount

    print("\n---------- Transaction Summary ----------")
    print("Total Deposits: Rs.", format(total_deposits, ".2f"))
    print("Total Withdrawals: Rs.", format(total_withdrawals, ".2f"))
    print("Number of Transactions:", len(transactions))
    print("Daily Withdrawal Used: Rs.",
          format(daily_withdrawal, ".2f"))
    print("Daily Withdrawal Remaining: Rs.",
          format(DAILY_WITHDRAWAL_LIMIT - daily_withdrawal, ".2f"))
    print("Current Balance: Rs.", format(balance, ".2f"))


# Main ATM menu
while True:
    print("\n================================")
    print("       WELCOME TO ATM")
    print("================================")
    print("1. Balance Inquiry")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Transaction Summary")
    print("6. Exit")
    print("================================")

    choice = input("Enter your choice (1-6): ").strip()

    if choice == "1":
        check_balance()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        transaction_history()

    elif choice == "5":
        transaction_summary()

    elif choice == "6":
        print("\nThank you for using our ATM.")
        print("Please take your card.")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
