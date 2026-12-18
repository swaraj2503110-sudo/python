a=int(input("enter your first no:"))
b=int(input("enter your second no:"))
c=int(input("enter your third no:"))

if(a>b and a>c):
    print("A is largest")
elif(b>c and b>a):
    print("B is largest")
else:
    print("C is largest")
