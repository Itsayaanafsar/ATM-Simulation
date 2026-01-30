import datetime
class ATM:

    def __init__(self, name, acc_no, pin, balance):
        self.name = name
        self.acc_no = acc_no
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def verify_pin(self, input_pin):
        if input_pin == self.pin:
            return True
        else:
            return False

    def record_transaction(self, transaction, amount):
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"{time} - {transaction}: ₹{amount}")

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
            return
        self.balance += amount
        self.record_transaction("Deposit", amount)
        print(f"Deposited: ₹{amount}. New balance: ₹{self.balance}")
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            self.record_transaction("Withdraw", amount)
            print(f"Withdrew: ₹{amount}. New balance: ₹{self.balance}")
    
    def check_balance(self):
        print(f"Current balance: ₹{self.balance}")
    
    def view_transaction_history(self):
        if not self.transactions:
            print("No transactions yet.")
        else:
            print("Transaction History:")
            for tx in self.transactions:
                print(tx)
    
    def change_pin(self, old_pin, new_pin):
        if old_pin == self.pin:
            self.pin = new_pin
            print("PIN changed successfully")
        else:
            print("Incorrect old PIN")

print("Welcome to the ATM Simulation")
name = input("Enter your name: ")
acc_no = input("Enter your account number: ")
pin = input("Set your 4-digit PIN: ")
balance = float(input("Enter initial balance: ₹"))
atm = ATM(name, acc_no, pin, balance)

while True:
    print("""
Choose an option:
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Change PIN
5. View Transaction History
6. Exit
""")
    choice = input("Enter your choice (1-6): ")
    
    if choice in ['1', '2', '3', '4', '5']:
        if not atm.verify_pin(input("Enter your PIN: ")):
            print("Incorrect PIN. Access denied.")
            continue
    
    if choice == '1':
        atm.check_balance()
    elif choice == '2':
        amount = float(input("Enter amount to deposit: ₹"))
        atm.deposit(amount)
    elif choice == '3':
        amount = float(input("Enter amount to withdraw: ₹"))
        atm.withdraw(amount)
    elif choice == '4':
        old_pin = input("Enter old PIN: ")
        new_pin = input("Enter new PIN: ")
        atm.change_pin(old_pin, new_pin)
    elif choice == '5':
        atm.view_transaction_history()
    elif choice == '6':
        print("Thank you for using the ATM Simulation. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")