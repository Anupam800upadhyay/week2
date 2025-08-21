#WAP to accept a number from 1 to 7 and display the name of the day, like 1 for Sunday, 2 for Monday, etc
day=int(input("Enter the week day:"))

if day == 1:
    print("sunday")
elif day == 2:
    print("Monday")
elif day == 3:
    print("tues")
elif day == 4:
    print("wed")
elif day == 5:
    print("thurs")
elif day == 6:
    print("fri")
elif day == 7:
    print("SATURDAY")
else:
    print("WRONG ENRTY")