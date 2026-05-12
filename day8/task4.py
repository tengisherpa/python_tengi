
def login_check(username,password):
    for i in userlogin:
        if (userlogin[username]==password):
            print("login")
            break     

userlogin={"ram":"ram123","sita":"sita123"}
username=input("enter username")
password=input("enter password")
login_check(username,password)