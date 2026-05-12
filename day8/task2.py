# ask user to enter a text,
# ask user the number of times they want to print the text
# using while print out the text as the specified number


def printtxt(text,num):   
    i=1
    while (i<=num):
        print(text)
        i+=1 
    
text=input("enter any text::")
num=int(input("enter the number of time you want to print the text::"))

printtxt(text,num)   
