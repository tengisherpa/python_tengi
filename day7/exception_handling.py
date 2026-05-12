try:
    a=int(input("enter any number"))
    print(a+10)
    
except ValueError:
    print("enter integer")
except NameError:
    print("a is not defined")
except:
    print("this is generalized except block")