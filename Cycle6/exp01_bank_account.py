class Bank:
    def assign(self):
        self.name = input("Enter name: ")
        self.accno = input("Enter account number: ")
        self.type = input("Enter account type: ")
        self.balance = int(input("Enter initial balance: "))
    def deposit(self):
        d = int(input("Enter deposit amount: "))
        self.balance = self.balance + d
    def withdraw(self):
        w = int(input("Enter withdrawal amount: "))
        if w <= self.balance:
            self.balance = self.balance - w
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    def display(self):
        print("\nAccount Details")
        print("Name:", self.name)
        print("Account Number:", self.accno)
        print("Account Type:", self.type)
        print("Balance:", self.balance)
b = Bank()
b.assign()
b.deposit()
b.withdraw()
b.display()
