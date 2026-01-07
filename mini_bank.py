class mini_bank:
    def __init__(self,name):
        self.name = input("Enter your Username:")
        self.password = input("Enter your Password:")
        self.history = []
        self.balance = 0

    def create_account():
        user_name = input("Enter you Username:")
        password = input("Enter you password:")
        if password == "":
            print("Password cannot be empty")
        elif password == password.lower():
            print("Password must contain at least one uppercase letter")
        elif password == password.upper():
            print("Password must contain at least one lowercase letter")
        elif password.isdigit():
            print("Password must contain at one letter")
        elif len(password) < 8:
            print("paswword must be atleast 8 characteres")
        else:
            print ("Account created succesfully")

    def login(user_name, password):
        user_name1 = input("enter you username:")
        password1 = input("enter you password:")
        if user_name == user_name1 and password == password1:
            print("Login succesfully")
        else:
            print("Invalid username or password")
            return False
        return True

    def deposit(self, deposit_amount):
        if deposit_amount <= 0:
            print("Invalid amount")
        else:
            self.balance += deposit_amount
            print(f"Deposit of {deposit_amount} succesful")
            self.history.append(f"Deposited {deposit_amount}")
        
    def withdraw(self, withdraw_amount):
        if withdraw_amount > self.balance:
            print("Insufficent funds")
        else:
            self.balance -= withdraw_amount
            self.history.append(f"Withdrew {withdraw_amount}")
            print(f"{withdraw_amount} withdrawn successfully")

    def check_balance(self):
        print(f" Current balance is {self.balance}")
        
    def transaction_history(self):
        print(f"{self.history}")


def main():
    print("Welcome to the BEST BANK IN THE WORLD")
    name = input("Enter your name:")
    account = mini_bank(name) 

    while True:
        print("\nChoose Option")
        print("\n 1.Deposit")
        print("\n 2.Withdraw")
        print("\n 3.Check Balance")
        print("\n 4.Check Transaction History")
        print("\n 5.Exit")

        choice = input("Enter your choice(1-5):")

        if choice == 1:
            deposit_amount = float(input("Enter your deposit amount:"))
            account.deposit(deposit_amount)
        elif choice == 2:
            withdraw_amount = float(input("Enter the amount you want to withdraw:"))
            account.withdraw(withdraw_amount)
        elif choice == 3:
            account.check_balance()
        elif choice == 4:
            account.transaction_history()
        elif choice == 5:
            print("Thank you for using the BEST BANK IN THE WORLD")
            break
        else:
            print("Invalid choice, choose between 1-5")

if __name__ == "__main__":
    main()
