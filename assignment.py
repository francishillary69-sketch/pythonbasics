x = int(input("What is your number? : "))

if x % 2 == 0:
    print("Number",x,"is even")
else:
    print("Number",x,"is odd")

print()

year = int(input("What year do you want to check? : "))

if year % 4 == 0:
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")