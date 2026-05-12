# create Employee class
# attributes & methods: name, salary, show_detail()
# create manager class extende Employee class
# attributes and method: department, show_manager_detail()

class employee():
    name:None
    salary=None
    
    def getdata(self,name,salary):
        self.name=name
        self.salary=salary
        
    def showdata(self):
        print("This is Employee Details")
        print(f"Name>>> {self.name}\n  Salary>>>{self.salary}\n")

class manager(employee):
    department=None
    
    def get_manager_info(self,department):
        self.department=department
        
    def show_manager_details(self):
        print("\nThis is Manager Details")
        print(f"Name>>>{self.name}\nSalary>>>{self.salary}\nDepartment>>>{self.department}\n")


m1=manager()
m1.getdata("James Rodri",45000)
m1.get_manager_info("Marketing")
m1.show_manager_details()

e1=employee()
e1.getdata("William Jack",85000)
e1.showdata()
        