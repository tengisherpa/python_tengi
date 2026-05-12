# Ecom CLI
# create a dictionary with username, password and usertype(buyer/seller)
# create a dictionary with product detail: name, description, price
# get user's username and password
# check if the username and password exists and correct and get the usertype from the dict of that user
# if yes: print login success
#     check the usertype:
#     if the usertype is buyer:
#       # show choices 1. view products 2. Buy Products: get what they want to buy and quantity: print total price price*quantity
#     if the usertype is seller:
#        # show choices 1. view my products 2. add products(product name, description, price) 
# if user doenot exist print a statement

# exception handling
# function based

userdata=[{"username":"ram","password":"ram123","type":"buyer"},{"username":"sita","password":"sita123","type":"seller"}]
product=[{ "name":"pen","price": 25, "description": "TechnoTip Pen"},{"name": "pencil","price":10,"description":"Doms Pencil"}]
def viewproduct():
    for i in product:
        print("Product name ==",i["name"])
        print("Product price==",i["price"])
        print("Product descriprion==",i["description"])

def buyproduct():
    p_name=input("enter product name")
    for i in product:
        if(p_name == i["name"]):
            p_qty=int(input("enter the product quantity"))
            print("your total price is",(p_qty*i["price"]))
        if(p_name not in i["name"]):
            print("product is not available")

def addproduct():
    p_name=input("enter product name")
    p_price=float(input("enter the price of product"))
    p_desc=input("enter the product description")
    new_product= {"name":p_name,"price":p_price,"description":p_desc}
    product.append(new_product)
    print("New Product is added. List are:")
    print(product)

username= input("enter username")
password= input("enter password")

for user in userdata:
    if(user["username"]== username and user["password"]==password):
        print("login")
        if(user["type"]=="buyer"):
            try:
                while True:
                    choice = int(input("Press  1 to view products and 2 to buy products"))
                    if(choice==1):
                        viewproduct()
                    elif(choice==2):
                        buyproduct()
                    else:
                        print("Please enter valid choice.")
                    repeat = input("do you want to continue(y/n)::")
                    if(repeat == "n"):
                        break
            except:
                print("Something Error")
        elif(user["type"]=="seller"):
            try:
                while True:
                    choice = int(input("press 1 to view my products 2 to add products"))
                    if(choice==1):
                        viewproduct()
                    elif(choice==2):
                        addproduct()
                    else:
                        print("Please enter valid choice.")
                    repeat = input("do you want to continue(y/n)::")
                    if(repeat == "n"):
                        break
            except:
                print("Somethings Error")