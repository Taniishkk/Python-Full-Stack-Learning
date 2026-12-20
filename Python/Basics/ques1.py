class Employee:
    emp_count = 0

    def __init__(self, name, designation, salary):
        self.name = name
        self.designation = designation
        self.salary = salary
        Employee.emp_count += 1

    def displayDetails(self):
        print("Name:", self.name)
        print("Designation:", self.designation)
        print("Salary:", self.salary)
        print("----------------------")


n = int(input("Enter number of employees: "))
employees = []

for i in range(n):
    print(f"\nEnter details for Employee {i+1}")
    name = input("Enter name: ")
    designation = input("Enter designation: ")
    salary = float(input("Enter salary: "))
    
    emp = Employee(name, designation, salary)
    employees.append(emp)

print("\nEmployee Details:\n")
for emp in employees:
    emp.displayDetails()

print("Total Employees:", Employee.emp_count)