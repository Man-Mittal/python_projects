from abc import ABC,abstractclassmethod
from datetime import datetime

class BankAccount(ABC):
    accounts = []
    def __init__(self,account_holder):
        self.account_holder = account_holder
        self.__balance = 0
        self.creation_date = datetime.now()
        self.creation_date = self.creation_date.strftime("%d-%m-%Y")
        self.account_status = "Active"
        self.transection_history = {}  # transection_history = {1:{'transection_id': 6546546, 'type':deposite, 'amount':13213, 'datetime':'DD-MM-YYYY HH:MM:SS'}}
        self.account_number = self.__generate_accountno()

    @abstractclassmethod
    def calculate_interest(self):
        pass

    @abstractclassmethod
    def calculate_minimum_balance(self):
        pass

    def deposit(self,amount):
        if not isinstance(amount,int):
            raise ValueError("amount should be integer.")
        if amount <= 0:
            print("Amount should be greater than zero.")
            return
        if self.account_status == "Blocked" or self.account_status == "Closed":
            print("Your account is Blocked or Closed")
            return
        self.__balance += amount
        dt = datetime.now()
        dt = dt.strftime("%d-%m-%Y %H:%M:%S")
        t_id = self.__generate_transection_id()
        self.transection_history[len(self.transection_history)+1] = {'transection_id':t_id,'type':'deposite','amount':amount,'datetime':dt }
        print("Amount Deposited!")

    def withdraw(self,amount):
        if not isinstance(amount,int):
            raise ValueError("amount should be integer.")
        if amount <= 0:
            print("Amount should be greater than zero.")
            return
        if amount> self.__balance:
            print("Unsufficient balance!")
            return
        if self.account_status == "Blocked" or self.account_status == "Closed":
            print("Your account is Blocked or Closed")
            return
        self.__balance -= amount
        dt = datetime.now()
        dt = dt.strftime("%d-%m-%Y %H:%M:%S")
        t_id = self.__generate_transection_id()
        self.transection_history[len(self.transection_history)+1] = {'transection_id':t_id,'type':'withdrawn','amount':amount,'datetime':dt }
        print("Amount Withdrawn!")

    def transfer(self,amount, receiver_account):
        if not isinstance(amount,int):
            raise ValueError("amount should be integer.")
        if amount <= 0:
            print("Amount should be greater than zero.")
            return
        if amount> self.__balance:
            print("Unsufficient balance!")
            return
        if self.account_status == "Blocked" or self.account_status == "Closed":
            print("Your account is Blocked or Closed")
            return
        self.__balance -= amount
        receiver_account.__balance += amount
        dt = datetime.now()
        dt = dt.strftime("%d-%m-%Y %H:%M:%S")
        t_id = self.__generate_transection_id()
        self.transection_history[len(self.transection_history)+1] = {'transection_id':t_id,'type':'sent','amount':amount,'datetime':dt}
        receiver_account.transection_history[len(self.transection_history)+1] = {'transection_id':t_id,'type':'received','amount':amount,'datetime':dt}
        print("Amount transfered!")
        return

    def check_balance(self):
        return self.__balance

    def block_account(self):
        self.account_status = "Blocked"
        return

    def activate_account(self):
        if self.account_status == "Closed":
            print("Closed account cannot be active again!")
            return
        self.account_status = "Active"
        return

    def close_account(self):
        self.account_status = "Closed"
        return

    def get_transaction_history(self):
        if not self.transection_history:
            print("No transection record found!")
            return
        print("========Transectioin History========")
        for i in self.transection_history:
            temp = self.transection_history[i]
            print(f"\ntransection ID : {temp['transection_id']}")
            print(f"type : {temp['type']}")
            print(f"amount : {temp['amount']}")
            print(f"date time : {temp['datetime']}")

    def __generate_transection_id(self):
        t_id = datetime.now()
        t_id = t_id.strftime("%m%Y%d%H%M%S")
        return t_id
        
    def __generate_accountno(self):
        if self.accounts:
            acc_no = self.accounts[-1]+1
        else:
            acc_no = 1000000
        self.accounts.append(acc_no)
        return acc_no