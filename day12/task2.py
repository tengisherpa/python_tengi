# create a Car class with attributes: model, brand, color,... and methods: get_detail, show_detail
# create 2 objects

class car:
    model:None
    brand:None
    color:None
    mileage:None
    
    def getdata(self,model,brand,color,mileage):
        self.model=model
        self.brand=brand
        self.color=color
        self.mileage=mileage

    
    def showdata(self):
        print(f"{self.model}\n{self.brand}\n{self.color}\n{self.mileage}\n")

c1=car()
c1.getdata(2022,"Nissan","Grey",15)
c1.showdata()

c2=car()
c2.getdata(2025,"BMW","Black",18)
c2.showdata()