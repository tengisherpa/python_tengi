class car:
    brand=None
    model=None
    color=None
    
    def getdata(self,brand,model,color):
        self.brand=brand
        self.model=model
        self.color=color
    
    def showdata(self):
        print(f"{self.brand}\n{self.model}\n{self.color}\n{self.battery}")

    
class ev(car):
    battery=None
    
    def getinfo(self,battery):
        self.battery=battery
    
    
ev1=ev()
ev1.getdata("BMW",2025,"Black")
ev1.getinfo("150 KW/hr")
ev1.showdata()


# a="this is data"
# print(a.capitalize())
