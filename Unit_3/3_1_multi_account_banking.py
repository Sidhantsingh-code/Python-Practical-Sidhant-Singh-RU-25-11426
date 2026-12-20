class BankAccount:
    total_accounts=0
    interest_rate=4.0
    def __init__(self,number,owner,balance=0):
        if not self.validate_account_number(number): raise ValueError("Account number must be 6-12 digits.")
        if balance<0: raise ValueError("Opening balance cannot be negative.")
        self._account_number=number
        self.owner=owner
        self.__balance=float(balance)
        self.history=[f"Opened with Rs. {balance:.2f}"]
        BankAccount.total_accounts+=1
    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6<=len(number)<=12
    def deposit(self,amount):
        if amount<=0: print("Amount must be positive."); return
        self.__balance+=amount; self.history.append(f"Deposited Rs. {amount:.2f}")
    def withdraw(self,amount):
        if amount<=0: print("Amount must be positive.")
        elif amount>self.__balance: print("Declined: insufficient balance (overdraft protection).")
        else:
            self.__balance-=amount; self.history.append(f"Withdrew Rs. {amount:.2f}")
    def transfer(self,other,amount):
        if other is self: print("Cannot transfer to same account.")
        elif amount<=0: print("Amount must be positive.")
        elif amount>self.__balance: print("Declined: insufficient balance.")
        else:
            self.__balance-=amount; other.__balance+=amount
            self.history.append(f"Transferred Rs. {amount:.2f} to {other._account_number}")
            other.history.append(f"Received Rs. {amount:.2f} from {self._account_number}")
    @classmethod
    def update_interest_rate(cls,rate):
        if rate<0: raise ValueError("Rate cannot be negative.")
        cls.interest_rate=rate
    def show(self):
        print(f"{self._account_number} | {self.owner} | Balance Rs. {self.__balance:.2f} | Interest {self.interest_rate}%")

def main():
    accounts={}
    while True:
        print("\n1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Show 6 Interest rate 7 History 0 Exit")
        choice=input("Choice: ").strip()
        try:
            if choice=="1":
                no=input("6-12 digit account number: ").strip()
                if no in accounts: print("Account already exists."); continue
                accounts[no]=BankAccount(no,input("Owner: "),float(input("Opening balance: ")))
                print("Account created.")
            elif choice in {"2","3","4","5","7"}:
                no=input("Account number: ").strip()
                if no not in accounts: print("Account not found."); continue
                acc=accounts[no]
                if choice=="2": acc.deposit(float(input("Amount: ")))
                elif choice=="3": acc.withdraw(float(input("Amount: ")))
                elif choice=="4":
                    target=input("Receiver account: ").strip()
                    if target not in accounts: print("Receiver not found.")
                    else: acc.transfer(accounts[target],float(input("Amount: ")))
                elif choice=="5": acc.show()
                else: print("\n".join(acc.history))
            elif choice=="6":
                BankAccount.update_interest_rate(float(input("New rate (%): "))); print("Rate updated.")
            elif choice=="0": break
            else: print("Invalid choice.")
        except ValueError as e: print("Input error:",e)
    print("Total accounts created:",BankAccount.total_accounts)

if __name__ == "__main__": main()
