class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance!")

    def show_balance(self):
        print("Current Balance:", self.balance)


# Main Program
acc = BankAccount()

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amt = float(input("Enter amount to deposit: "))
        acc.deposit(amt)

    elif choice == 2:
        amt = float(input("Enter amount to withdraw: "))
        acc.withdraw(amt)

    elif choice == 3:
        acc.show_balance()

    elif choice == 4:
        print("Thank you for using the bank!")
        break

    else:
        print("Invalid choice! Try again.")
