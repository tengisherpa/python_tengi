# todo:
# Mark Evaluator (also implement while loop)
# ask user for exam mark
# if the mark is greater than or equal to 90 and less than 100: print a statment(eg. Excellent)
# if the mark is greater than or equal to 80 and less than 90: print a statment
# if the mark is greater than or equal to 70 and less than 80: print a statment
# if the mark is greater than or equal to 60 and less than 70: print a statment
# if the mark is greater than or equal to 50 and less than 60: print a statment
# if the mark is greater than or equal to 40 and less than 50: print a statment
# if the mart is less than 40 print a statment
# if the user input is negative or greater than 100: print a statement


while True:
    marks=float(input("enter marks::"))
    if (marks>=90 and marks<=100): 
        print("A+")
    elif (marks>=80 and marks<=90):
        print("A")
    elif (marks>=70 and marks<=80):
        print("B+")
    elif (marks>=60 and marks<=70):
        print("B")
    elif (marks>=50 and marks<=60):
        print("C+")
    elif (marks>=30 and marks<=40):
        print("C")
    elif (marks>=20 and marks<=30):
        print("D+")
    elif (marks>=10 and marks<=20):
        print("D")
    elif (marks>=0 and marks<=10):
        print("E")
    elif(marks<0):
        print("numberis less than 0")
    else:
        print("number is greater than 100")
    repeat=input("Do you want to continue.(y/n)")
    if repeat=="n":
        break
    