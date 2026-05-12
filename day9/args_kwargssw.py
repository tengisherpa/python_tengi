
# def add(*args):
#     total=0
#     for i in args:
#         total+=i
#         print(total)
        
# add(5,8)
# add(5,8,9)
# add(5,8,9,15)

# def intro(**kwargs):
#     print(kwargs.items())
#     print(kwargs.keys())
#     print(kwargs.values())
#     for i,j in kwargs.items():
#         print(f"{j}:{i}")

# intro(name="ram",age=20)
# intro(name="ram",age=20,add="ktm")    
    
# x=10  
# def add(a,b):
#     c=a+b
#     print(c)
#     print(x)
#     return c

# d=add(10,10)
# print(d)
# print(x)

# def greet(a):
#     print("hello")
#     a()
# def intro():
#     print("i am tengi")

# greet(intro)

def greet(a):
    print("hello")
    a()
    
@greet
def intro():
    print("i am tengi")

