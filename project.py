# Nazanin Keramat
import random
import csv
import os
from string import digits as num

print("""
1- Create an account
2- Deposit csvto the account
3- Withdraw from the account
4- View the account balance
5- Transfer to another person's account (whose account has already been created)
6- exit
""")

account_numbers = []
accounts = []
FILE_NAME = r"C:\Users\Nazanin\Desktop\NazaninKeramat_project.csv"
current_account = None


class bank:

    def __init__(self, Fname, Lname, phone, nationalID, balance):
        self.Fname = Fname
        self.Lname = Lname
        self.phone = phone
        self.nationalID = nationalID
        self.balance = float(balance)
        self.account_number = self.generateAccountNumber()
        accounts.append(self)

    def generateAccountNumber(self):
        while True:
            random_bank_num = ""
            for i in range(16):
                random_bank_num += random.choice(num)
            random_bank_num = int(random_bank_num)
            if random_bank_num not in account_numbers:
                account_numbers.append(random_bank_num)
                return random_bank_num

    def save_account(self):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            for acc in accounts:
                writer.writerow([
                    acc.Fname,
                    acc.Lname,
                    acc.phone,
                    acc.nationalID,
                    acc.balance,
                    acc.account_number
                ])

    def deposit_to_account(self, deposit):
        self.balance = self.balance + deposit
        print("Done.")
        self.save_account()

    def withdraw_to_account(self, Withdraw):
        if self.balance - Withdraw > 0:
            self.balance = self.balance - Withdraw
            print("Done.")
            self.save_account()
        else:
            print("Not enough balance")

    def get_balance(self):
        return self.balance

    def find_account(self,acc_num):
        for acc in accounts:
            if acc.account_number == acc_num:
                return acc
        return None

    def Transfer_to_other(self, other_num, amonth):
        other = self.find_account(other_num)
        if other:
            if self.balance >= amonth:
                self.balance -= amonth
                other.balance += amonth
                print("Transfer Done.")
                self.save_account()
            else:
                print("Not enough balance")
        else:
            print("Account not found")


if os.path.exists(FILE_NAME):
    account_numbers=[]  
    accounts=[]  
    
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row:
                acc = bank(row[0], row[1], row[2], row[3], float(row[4]))
                acc.account_number = int(row[5])
                account_numbers.append(acc.account_number)

Flag = True
while Flag:
    user_input = input("Please press a key : ")
    
    if user_input == "1":

        user_name=input("Please type your FIRSTNAME : ")
        while len(user_name) < 1 or user_name.isalpha==False:
            print("Invalid!The length must be at least 2 character.")
            user_name=input("Please type your FIRSTNAME : ")

        user_lname=input("Please type your LASTNAME : ")
        while len( user_lname) < 1 or user_lname.isalpha==False:
            print("Invalid!The length must be at least 2 character.")
            user_lname=input("Please type your LASTNAME : ")
            
        
        user_phone = input("Please type your PHONE NUMBER : ")
        while len(user_phone) != 11 or not user_phone.isdigit():
            print("Invalid! The phone number must be 11 digits (ex. 09108077777)")
            user_phone = input("Please type your PHONE NUMBER : ")

        user_id = input("Please type your NATIONAL ID CARD NUMBER : ")
        while len(user_id) != 10 or not user_id.isdigit():
            print("Invalid! The ID number must be 10 digits.")
            user_id = input("Please type your NATIONAL ID CARD NUMBER : ")

        user_balance = float(input("Please type your BALANCE : "))
        name_instance = bank(user_name, user_lname, user_phone, user_id, user_balance)
        current_account = name_instance
        name_instance.save_account()
        print("your CardNumber(AccountNumber) is : ", name_instance.account_number)

    if user_input == "2":
        if current_account is None:
            print("Please create an account first.")
            continue
        deposit = float(input("Enter the deposit to the account : "))
        if deposit <= 0:
            print("Amount must be positive.")
            continue
        current_account.deposit_to_account(deposit)

    if user_input == "3":
        if current_account is None:
            print("Please create an account first.")
            continue
        withdraw = float(input("Enter the withdraw to the account : "))
        if withdraw <= 0:
            print("Amount must be positive.")
            continue
        current_account.withdraw_to_account(withdraw)

    if user_input == "4":
        if current_account is None:
            print("Please create an account first.")
            continue
        print(f"Your total balance is {current_account.get_balance()} .")

    if user_input == "5":
        if current_account is None:
            print("Please create an account first.")
            continue
        anothers_card_num = int(input("Enter the account number you want to transfer money to : "))
        amonth_money_transfer = float(input("Please type the amount of money that you want to transfer : "))
        current_account.Transfer_to_other(anothers_card_num, amonth_money_transfer)

    if user_input == "6":
        print("You exit.")
        Flag = False
