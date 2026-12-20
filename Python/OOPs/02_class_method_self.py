class Employee:
     company = "Google"
     
     def __init__(self,name,salary):
         self.name = name 
         self.salary = salary 
         
     def Display(self):
         print("Company name is :",self.company)
         print("Name of employee is :",self.name)
         print("Salary of employee is :",self.salary)
     
     @classmethod    
     def change_company(cls,company_name):
         cls.company = company_name
         
emp1 = Employee("Tanishk",300000)
emp2 = Employee("Raj",400000)

emp1.Display()
emp2.Display()

Employee.change_company("Microsoft")

emp1.Display()
emp2.Display()
        
          
    