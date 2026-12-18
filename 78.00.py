a=int(input("enter your first sub marks:"))
b=int(input("enter your second sub marks:"))
c=int(input("enter your third sub marks:"))
d=int(input("enter your fourth sub marks:"))
e=int(input("enter your fifth sub marks:"))
total=a+b+c+d+e
per=(total/500)*100
if(per>90):
    print("A Grade",per)
elif(per>80):
    print("B",per)
elif(per>70):
    print("C",per)
else:
    print("D",per)
