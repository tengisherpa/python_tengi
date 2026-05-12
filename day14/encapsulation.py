# encapsulation : code single unit  bind , data hiding : direcr access if data through object us restricted

class login:
    def __init__(self,email,password):
        self.email=email
        self.password=password
        
    def showdata(self):
        print(f"""email : {self.email} 
password: {self.password}""")
    
    def display(self):
        self.showdata()
    
l=login("username@gmail.com","Nepal123")
l.display()