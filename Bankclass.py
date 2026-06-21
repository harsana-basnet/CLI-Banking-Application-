
import random
class Bank:
    def __init__(self,account_name,initial_balance):
        self.account_name = account_name
        self.initial_balance = initial_balance
        self.account_number = "".join(str(random.randint(0,9)) for i in range(16))

        print(self.account_name)
        print(self.initial_balance)
        print(self.account_number)

    def deposit(self,amount):
        if amount > 0:
            self.initial_balance += amount
            print('-'*30)
            print(f'RS.{amount} has been deposited to A/C no. {self.account_number}')
            print('-'*30)
        else:
            print('Deposit amount must be more than 0.')

    def withdraw(self,amount):
        if amount < self.initial_balance:
            self.initial_balance -= amount
            print('-'*30)
            print(f'RS.{amount} has been withdrawn to A/C no. {self.account_number}')
            print('-'*30)
        else:
            print('withdrawl amount must be lower than balance amount.')

        #function to print login details.
    def print_details(self):
            print('-'*30)
            print(f'Account name :{self.account_name}')
            print(f'Account number:{self.account_number}')
            print(f'Account balance:{self.initial_balance}')

