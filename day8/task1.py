def sum(a,b):
    print(a+b)
def diff(a,b):
    print(a-b)
def mul(a,b):
    print(a*b)
def div(a,b):
    print(a/b)
a=float(input("enter first number")) #asking value from user
b=float(input("enter second number"))
op=input("enter operator") #asking operator from user

if op=="+": # if op is +, add two numbers
    sum(a,b)
elif op=="-": # if op is - , subtract two numbers
    diff(a,b)
elif op=="*": # if op is *, multiple two numbers
    mul(a,b)
elif op=="/": # if op is /, divide two numbers
    div(a,b)
else:
    print("invalid operator")