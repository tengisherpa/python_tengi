# Simple Calulator
# a=10 # define two variables and assigne numbers in them
# b=20
# op="+" # define a variable(op) and assigne a symbole(+,-,*,/)

a=float(input("enter first number")) #asking value from user
b=float(input("enter second number"))

op=input("enter operator") #asking operator from user

if op=="+": # if op is +, add two numbers
    print(a+b)
elif op=="-": # if op is - , subtract two numbers
    print(a-b)
elif op=="*": # if op is *, multiple two numbers
    print(a*b)
elif op=="/": # if op is /, divide two numbers
    print(a/b)
else:
    print("invalid operator")