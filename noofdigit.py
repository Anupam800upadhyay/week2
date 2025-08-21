#read N,print NO of digit in N.
n=int(input("Enter the digit:"))
count=0
i=1
while (n>0):
    n=n//10
    count+=1

print(count)
