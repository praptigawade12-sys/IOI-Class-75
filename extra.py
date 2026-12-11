x = open("extra.txt","w")
x.write("Name : Prapti \n")
x.write("Class : Nine \n")
x.write("Age : Fourteen \n")
x.write("My name is Prapti")
x.close()


x = open("extra.txt","r")
print(x.read())
x.close()

x = open("extra.txt","r")
n = x.readlines()
c = 0
for i in n:
    c += 1
print("No. of lines :",c)
x.close()


x = open("extra.txt","r")
m = x.read()
c = m.split()
print(len(c))