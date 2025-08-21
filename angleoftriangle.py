#you given 3 angles of a triangle .
a=int(input("Enter Ist  angle"))
b=int(input("Enter IInd  angle"))
c=int(input("Enter IIIrd  angle"))
sum = a+b+c

if(sum==180 and (a!=0 and b!=0 and c!=0) ):
    print("Enter angle are angles of a triangle")
else:
    print("not a triangle")
