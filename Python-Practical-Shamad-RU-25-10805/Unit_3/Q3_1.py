
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 3
# Question No: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_no, name, balance):
        self._account_no = account_no
        self.name = name
        self.__balance = balance
        self.transactions = []

        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        else:
            self.__balance += amount
            self.transactions.append("Deposited: " + str(amount))
            print("Amount deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            self.transactions.append("Withdrawn: " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other_account, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.__balance:
            print("Insufficient balance for transfer.")
        else:
            self.__balance -= amount
            other_account.__balance += amount

            self.transactions.append("Transferred: " + str(amount))
            other_account.transactions.append("Received: " + str(amount))

            print("Transfer successful.")

    def show_balance(self):
        print("Account Number:", self._account_no)
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)

    def show_transactions(self):
        print("\nTransaction History:")

        if len(self.transactions) == 0:
            print("No transactions available.")
        else:
            for transaction in self.transactions:
                print(transaction)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")
        else:
            print("Invalid interest rate.")

    @staticmethod
    def validate_account_number(account_no):
        return account_no.isdigit() and len(account_no) == 10


accounts = {}

while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Show Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        account_no = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(account_no):
            print("Invalid account number.")
        elif account_no in accounts:
            print("Account already exists.")
        else:
            name = input("Enter account holder name: ")

            try:
                balance = float(input("Enter opening balance: "))

                if balance < 0:
                    print("Balance cannot be negative.")
                else:
                    accounts[account_no] = BankAccount(account_no, name, balance)
                    print("Account created successfully.")

            except ValueError:
                print("Please enter a valid balance.")

    elif choice in ["2", "3", "4", "5", "6"]:
        account_no = input("Enter account number: ")

        if account_no not in accounts:
            print("Account not found.")
            continue

        account = accounts[account_no]

        if choice == "2":
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Enter a valid amount.")

        elif choice == "3":
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Enter a valid amount.")

        elif choice == "4":
            receiver_no = input("Enter receiver account number: ")

            if receiver_no not in accounts:
                print("Receiver account not found.")
            elif receiver_no == account_no:
                print("Cannot transfer to the same account.")
            else:
                try:
                    amount = float(input("Enter transfer amount: "))
                    account.transfer(accounts[receiver_no], amount)
                except ValueError:
                    print("Enter a valid amount.")

        elif choice == "5":
            account.show_balance()

        elif choice == "6":
            account.show_transactions()

    elif choice == "7":
        try:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest_rate(rate)
        except ValueError:
            print("Enter a valid rate.")

    elif choice == "8":
        print("Total Accounts:", BankAccount.total_accounts)
        print("Current Interest Rate:", BankAccount.interest_rate, "%")

    elif choice == "9":
        print("Thank you for using our banking system.")
        break

    else:
        print("Invalid choice. Try again.")
