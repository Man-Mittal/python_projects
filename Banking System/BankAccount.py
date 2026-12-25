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
        self.transection_history = {}
        self.account_number = self.__generate_accountno()

    def __generate_accountno(self):
        if self.accounts:
            acc_no = self.accounts[-1]+1
        else:
            acc_no = 1000000
        self.accounts.append(acc_no)
        return acc_no