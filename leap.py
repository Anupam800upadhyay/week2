#WAP to check whether a year is a leap year or not
LY=int(input("Enter the leap year which you went to check:"))
if((LY%4==0) or  (LY%100!=0 and LY%400 ==0 )):
   print("Enter year is leap year:")
else:
    print("Enter year is not a  leap year:")