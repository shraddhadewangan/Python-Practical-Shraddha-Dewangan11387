
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 3
# Question No: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, name, balance=0):
        self._account_no = account_no
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and len(account_no) == 10

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
            return

        self.__balance += amount
        self.history.append(f"Deposited: Rs.{amount}")
        print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient balance! Overdraft denied.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrawn: Rs.{amount}")
            print("Withdrawal successful!")

    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Invalid transfer amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            receiver.__balance += amount
            self.history.append(
                f"Transferred Rs.{amount} to {receiver.name}"
            )
            receiver.history.append(
                f"Received Rs.{amount} from {self.name}"
            )
            print("Transfer successful!")

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self._account_no)
        print("Balance: Rs.", self.__balance)

    def show_history(self):
        print("\nTransaction History:")
        for transaction in self.history:
            print(transaction)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest rate updated:", rate, "%")


accounts = {}

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("0. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 0:
            print("Thank you for using our bank!")
            break

        elif choice == 1:
            acc = input("Enter 10-digit account number: ")

            if not BankAccount.validate_account(acc):
                print("Invalid account number!")
            elif acc in accounts:
                print("Account already exists!")
            else:
                name = input("Enter account holder name: ")
                balance = float(input("Enter opening balance: "))

                if balance < 0:
                    print("Balance cannot be negative.")
                else:
                    accounts[acc] = BankAccount(
                        acc, name, balance
                    )
                    print("Account created successfully!")

        elif choice in [2, 3, 5, 6]:
            acc = input("Enter account number: ")

            if acc not in accounts:
                print("Account not found!")
                continue

            account = accounts[acc]

            if choice == 2:
                account.deposit(float(input("Amount: ")))

            elif choice == 3:
                account.withdraw(float(input("Amount: ")))

            elif choice == 5:
                account.show_balance()

            elif choice == 6:
                account.show_history()

        elif choice == 4:
            sender = input("Sender account number: ")
            receiver = input("Receiver account number: ")

            if sender not in accounts or receiver not in accounts:
                print("Account not found!")
            elif sender == receiver:
                print("Cannot transfer to the same account!")
            else:
                amount = float(input("Transfer amount: "))
                accounts[sender].transfer(
                    accounts[receiver], amount
                )

        elif choice == 7:
            rate = float(input("New annual interest rate (%): "))
            if rate < 0:
                print("Invalid rate!")
            else:
                BankAccount.update_interest_rate(rate)

        elif choice == 8:
            print("Total Accounts:", BankAccount.total_accounts)

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
