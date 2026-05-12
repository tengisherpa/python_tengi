# create a Animal class with attributes: name, eye, ear, legs and methods: get_detail, show_detail
# # create 3 objects

class animal:
    name=None
    eye=None
    ear=None
    legs=None
    
    def getdata(self,name,eye,ear,legs):
        self.name=name
        self.eye=eye
        self.ear=ear
        self.legs=legs
    
    def showdata(self):
        print(self.name)
        print(self.eye)
        print(self.ear)
        print(self.legs)
    
a1=animal()
a1.getdata("dog","red","black","four")
a1.showdata()
a2=animal()
a2.getdata("cat","blue","green","four")
a2.showdata()
a3=animal()
a3.getdata("cow","black","blue","four")
a3.showdata()
        