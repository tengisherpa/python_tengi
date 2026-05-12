#slicing to get multiiple data(Subset) from sequential datatype

a="hello, world"
print(a[0:12]) #to print world start index is inclusive but last index is exclusive
print(a[0:12:2]) #to print in step

b = "Mindrisers"    #  print Mind, risers, riser, Mindriser
print(b[0 : 4])
print(b[4 : 10])
print(b[4 : 9])
print(b[0 : 9])

my_list = ["using", 'index', 'number', 'string', 'single', 'data']   
print(my_list[2:4]) # print 'number', 'string'
my_list[2:4]="ram","sfdjka","askfjasf" # change the data from index 2 to 4
print(my_list)

a="hello, world"
print(a[:: 2]) #print the even word
print(a[1 : 12 : 2]) #print the odd word
print(a[::-1]) #print the reverese

word = ["p","r","o","i","n","g"]
word[3:3]= "g","r","a","m","m" # add "gramm" and print the programming
print(word)

hobbies=["reading","painting","travelling"] #create a list of hobbies
print(f"i like {hobbies[0]}") #print out sentance includind single hobbies in the list
print(f"i like {hobbies[1]}") #print out sentance includind single hobbies in the list
print(f"i like {hobbies[2]}") #print out sentance includind single hobbies in the list

details=["ram","kapan","50","984141414",["reading","painting","travelling"]] # create a list of details
print("my name is",details[0])
print("my address is",details[1])
print("my age is",details[2])
print("my phone number is",details[3])
print("my hobbies are")
print(details[4][0])
print(details[4][1])
print(details[4][2])

details=["ram","kapan","50","984141414"] # change the age of user and print the output in tuple
details[2]="20"
print(tuple(details))
print(set(details))
