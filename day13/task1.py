# create a Animal class with attributes: eye, ear, legs and methods: get_detail, show_detail
# create dog class that inherits Animal class: add name att, movement(), get_name(), show_detail override
# create cat class that inherits Animal class: add name att, sound(), get_name(),show_detail override
# create 2 objects of dog
# create 2 objects of cat

class animal():
    eye=None
    ear=None
    legs=None
    
    def getdata(self,eye,ear,legs):
        self.eye=eye
        self.ear=ear 
        self.legs=legs   
    
    def showdata(self):
        print(f"{self.eye}\n{self.ear}\n{self.legs}\n")

class dog(animal):
    name=None
    
    def movement(self):
        print("this is dogs movement")
    
    def getname(self,name):
        self.name=name
     
    def showdata(self):
        print(f"{self.eye}\n{self.ear}\n{self.legs}\n{self.name}\n")

class cat(animal):
    name=None
    
    def sound(self):
        print("meow meow")
    
    def getname(self,name):
        self.name=name
     
    def showdata(self):
        print(f"{self.eye}\n{self.ear}\n{self.legs}\n{self.name}\n")
        
d1=dog()
d1.getdata("red eye","best nose",4)
d1.getname("Tommy")
d1.showdata()
d1.movement()

d2=dog()
d2.getdata("black eye","good nose",4)
d2.getname("Jimmy")
d2.showdata()
d2.movement()

c1=cat()
c1.getdata("cat green eye","cat best nose",4)
c1.getname("Alice")
c1.showdata()
c1.sound()

c2=cat()
c2.getdata("cat blue eye","cat good nose",4)
c2.getname("Simi")
c2.showdata()
c2.sound()

