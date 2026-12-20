class BankAccount:
    def __init__(self,name,__balance):
        self.name = name
        self.__balance = __balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if(amount>0):
            self.amount = amount
            self.__balance += self.amount
            return self.amount
        else:
            return "invalid deposit !"
    
    def withdraw(self,amount):
        self.amount = amount
        if(self.amount<=self.__balance):
            self.__balance -= self.amount
            return self.amount
        else:
            return "Insufficient Balance !"
            
            
acc1 = BankAccount("tanishk",5000)
print("initial balance : ",acc1.get_balance())
print("deposit : ",acc1.deposit(2000))
print("withdrawn : ",acc1.withdraw(3000))
acc1.withdraw(10000)
print("deposit : ",acc1.deposit(-2000))
print("final balance :",acc1.get_balance())


