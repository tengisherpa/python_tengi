
import json

def register(username,password):
    f=open('userdetail.txt','a')
    dict ={username:password}
    json_dict=json.dumps(dict) #dict to json
    f.write(json_dict+'-')
    f.close()
    print("Username registered")

def login(username,password):
    f=open('userdetail.txt','r')
    a=f.read().split('-')
    f.close()
    print(a)
    for i in a:
        dict=json.loads(i)            # convert json to dixct
        if username in dict and dict[username]==password:
            print("login")
        else:
            print("Username or password is incorrect")

choice=input("1.Register \n2.Login\n")
name=input("enter username")
passw=input("enter password")
if choice=="1":
    register(name,passw)
elif choice=="2":
    login(name,passw)
else:
    print("enter from 1 or 2")
