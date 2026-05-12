def check_result(marks):
    if (marks >= 90 and marks <= 100): 
        print("A+")
    elif (marks >= 80 and marks <= 90):
        print("A")
    elif (marks >= 70 and marks <= 80):
        print("B+")
    elif (marks >= 60 and marks <= 70):
        print("B")
    elif (marks >= 50 and marks <= 60):
        print("C+")
    elif (marks >= 30 and marks <= 40):
        print("C")
    elif (marks >= 20 and marks <= 30):
        print("D+")
    elif (marks >= 10 and marks <= 20):
        print("D")
    elif (marks >= 0 and marks <= 10):
        print("E")
    elif marks < 0:
        print("number is less than 0")
    else:
        print("number is greater than 100")
while True:
    marks = float(input("enter marks:: "))
    check_result(marks)  
    repeat = input("Do you want to continue (y/n): ")
    if repeat == "n":
        break