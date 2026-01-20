# Bank account manger
import datetime as dt
class Bank:

    def __init__(self,a,b):
        self.__account=a
        self.__balance=b
        print(f'{"="*9} Welcome to SBI {"="*9}')


    def get_account_number(self):
        return self.__account
        

    def get_balance(self):
        return self.__balance
    
    def set_balance(self,amount):
        self.__balance=amount

    def __add__(self,other):
        self.__balance+=other
        return self
    
    def __sub__(self,other):
        self.__balance-=other
        return self
    
      
x=Bank("SBIN4621",7490)
print(" ---- Account Details ----\n ")
print("Account no:",x.get_account_number())
print("Balance:",x.get_balance())
z=""
print("\n----Options----\n| 1. Deposit\n| 2. withdraw\n| 3. Exit\n")

while(z!="exit"):
    z=input("Enter any of the above option:").lower()
    if z=="deposit"or z=="1":
        d=int(input("Deposit amount:"))
        if d>100000:
            print("Maximum deposit amount 1,00,000")
        else:    
            x+d
            print("\nUpdated time:",dt.datetime.now())
            print("New balance:",x.get_balance(),"\n")
    elif(z=="withdraw"or z=="2"):
        w=int(input("Withdraw:"))
        if(w>x.get_balance()):
            print("Insufficient Balance")
        else: 
            x-w 
            print("\nUpdated time:",dt.datetime.now())  
            print("New balance:",x.get_balance(),"\n")
    elif(z=="exit"or z=="3"):
        print("Thank you for using us...\n")  

    else:
        print("Invalid entry")    
