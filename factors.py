# print all factor /divisor of a given +ve number

num = int(input("Enter a positive number: "))

i = 1
while (i <= num): #while(true)
    if (num % i == 0):
        print(i)
    i += 1
else:
    print("Wrong entry")

            