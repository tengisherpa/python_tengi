
# file handling: read, write, edit

#  file open
# f= open('day11/file.txt','r')
# a=f.read()
# f.close()
# print(a)

# file write('w')

# f= open('day11/file.txt','w') #overwrites the previous data , if file doesnot exists then crete new one
# f.write('write mode')
# f.close()

# file append mode('a')
f= open('day11/file.txt','a') #if file doesnot exist then create new file and insert data, but if exisit then it wwill add new data
f.write(" new add")
f.close()









