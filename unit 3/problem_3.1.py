# Multi-Account Banking Application Classes, Constructors, Encapsulation & Class Variables
# Pratish patel (RU-25-11002)
import math
# Global lambda function
interest_calculator = lambda balance, rate: balance * rate / 100
# Custom Exception
class NegativeSqrtError(Exception):
    pass


class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, name, balance):

        self._account_number = acc_no
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    # Deposit
    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.__balance += amount
        self.history.append("Deposited: " + str(amount))

        print("Amount deposited successfully!")

    # Withdraw with overdraft protection
    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful!")

    # Transfer money
    def transfer(self, other, amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))

            print("Transfer successful!")

    # Display balance
    def show_balance(self):
        print("Account Number:", self._account_number)
        print("Name:", self.name)
        print("Balance:", self.__balance)

    # Display transaction history
    def show_history(self):

        print("\nTransaction History:")

        for item in self.history:
            print(item)

    # Class method
    @classmethod
    def update_interest(cls, rate):

        if rate < 0:
            raise ValueError("Interest rate cannot be negative")

        cls.interest_rate = rate
        print("Interest rate updated!")

    # Static method
    @staticmethod
    def validate_account(acc_no):

        return acc_no.isdigit() and len(acc_no) == 10


# Dictionary to store accounts
accounts = {}


# Main menu
while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Calculate Interest")
    print("9. Square Root Calculator")
    print("10. Total Accounts")
    print("11. Exit")

    try:

        choice = int(input("\nEnter your choice: "))

        if choice == 1:

            acc = input("Enter 10-digit account number: ")

            if not BankAccount.validate_account(acc):
                print("Invalid account number!")
                continue

            if acc in accounts:
                print("Account already exists!")
                continue

            name = input("Enter account holder name: ")
            balance = float(input("Enter initial balance: "))

            if balance < 0:
                raise ValueError("Balance cannot be negative")

            accounts[acc] = BankAccount(acc, name, balance)

            print("Account created successfully!")

        elif choice == 2:

            acc = input("Enter account number: ")

            if acc not in accounts:
                print("Account not found!")
                continue

            amount = float(input("Enter deposit amount: "))
            accounts[acc].deposit(amount)

        elif choice == 3:

            acc = input("Enter account number: ")

            if acc not in accounts:
                print("Account not found!")
                continue

            amount = float(input("Enter withdrawal amount: "))
            accounts[acc].withdraw(amount)

        elif choice == 4:

            sender = input("Enter sender account: ")
            receiver = input("Enter receiver account: ")

            if sender not in accounts or receiver not in accounts:
                print("Account not found!")
                continue

            amount = float(input("Enter transfer amount: "))

            accounts[sender].transfer(accounts[receiver], amount)

        elif choice == 5:

            acc = input("Enter account number: ")

            if acc in accounts:
                accounts[acc].show_balance()
            else:
                print("Account not found!")

        elif choice == 6:

            acc = input("Enter account number: ")

            if acc in accounts:
                accounts[acc].show_history()
            else:
                print("Account not found!")

        elif choice == 7:

            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest(rate)

        elif choice == 8:

            acc = input("Enter account number: ")

            if acc not in accounts:
                print("Account not found!")
                continue

            balance = interest_calculator(
                accounts[acc]._BankAccount__balance,
                BankAccount.interest_rate
            )

            print("Interest Amount:", balance)

        elif choice == 9:

            num = float(input("Enter number: "))

            if num < 0:
                raise NegativeSqrtError(
                    "Square root of negative number is not allowed"
                )

            print("Square Root:", math.sqrt(num))

        elif choice == 10:

            print("Total Accounts:", BankAccount.total_accounts)

        elif choice == 11:

            print("Thank you for using our bank!")
            break

        else:
            print("Invalid choice!")

    except ValueError as e:
        print("Value Error:", e)

    except OverflowError:
        print("Overflow Error: Number is too large!")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    finally:
        print("Operation completed.")
