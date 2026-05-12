userlogin = {"ram":"ram123","sita":"sita123","hari":"hari123"}
userblc = {"ram":10000,"sita":20000,"hari":30000}

def firstchoice(username):
    print("Balance:", userblc[username])   

def secondchoice(username):
    deposit = int(input("Enter the amount: ")) 
    userblc[username] += deposit
    print("New balance is", userblc[username])

def thirdchoice(username):
    withdraw = int(input("Enter the amount: ")) 
    if userblc[username] < withdraw:
        print("Insufficient Balance")
    else:
        userblc[username] -= withdraw
        print("New balance is", userblc[username])  

username = input("Enter username: ")
password = input("Enter password: ")

if username in userlogin and userlogin[username] == password:

    while True:
        choice = int(input("Press 1: View balance 2: Deposit 3: Withdraw: ")) 
        
        if choice == 1:
            firstchoice(username)
        elif choice == 2:
            secondchoice(username)
        elif choice == 3:
            thirdchoice(username)
        else:
            print("Enter number from 1 to 3")

        repeat = input("Do you want to continue (y/n): ")
        if repeat.lower() == "n":
            break

else:
    print("Username or password is wrong")