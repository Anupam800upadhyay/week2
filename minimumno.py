#wap to find min number in 3 number
a=int(input("Enter 1  number"))
b=int(input("Enter 2  number"))
c=int(input("Enter 3  number"))

if(a<b and a<c):
    print(a,"is minimun")
elif (b<c):
    print( b,"is minimun")
else:
    print(c, "is minimun")
