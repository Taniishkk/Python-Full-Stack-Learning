class User:
    def __init__(self,name,email):
        self.name = name
        self.email = email
        
    def Display(self):
        print("Name :",self.name)
        print("Email :",self.email,"\n")
        
class Admin(User):
    def __init__(self,name,email,role):
        super().__init__(name,email)
        self.role = role
    def show_role(self):
        print("Role : ",self.role)
        
user1 = User("Tanishk","tanishk1709")
admin1 = Admin("Tanishk","tanishk1709","SDE")

user1.Display()
admin1.Display()
admin1.show_role()