
class student:
    name=None
    grade=None
    address=None
    
    def __init__(self,name,grade,address):
        self.name=name
        self.grade=grade
        self.address=address

    
    def showdata(self):
        print("this is method")
        print(self.name)
        print(self.grade)
        print(self.address)
    
    # def getdata(self,name,grade,address):
    #     self.name=name
    #     self.grade=grade
    #     self.address=address
    
    
s1=student("ram",11,"tokha")
# print(s1.name)
# print(s1.grade)
# print(s1.address)
# s1.getdata("ram",11,"tokha")
s1.showdata()


# s=student()
# print(s.address)
# s.gender="male"
# print(s.gender)