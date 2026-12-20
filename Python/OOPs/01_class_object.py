class Product:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def display(self):
        print("Name of product : ",self.name)
        print("Price of product : ",self.price)
        print("Quantity of product : ",self.quantity)
        
    def total_price(self):
        return self.price * self.quantity
    
product1 = Product("Pen",5,10)
product2 = Product("Book",200,5)

product1.display()
print(product1.total_price())
product2.display()
print(product2.total_price())


        
        