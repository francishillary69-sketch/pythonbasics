#write a simple calculator program that prompts users to enter first number, operator(+,-,*,/), second number then it returns the output based on values.
#It should display message 'You have entered an invalid operator' incase operator is not among the four given

x = float(input("What is your first number? : "))
calculation = input("What do you wish to calculate? : ")
y = float(input("What is your second number? : "))

if calculation == "+" :
    print("Your answer is",x+y)

elif calculation == "-":
    print("Your answer is",x-y)

elif calculation == "*":
    print("Your answer is",x*y)

elif calculation == "/":
    print("Your answer is",x/y)

else:
    print("Invalid operator! Please run the program again and choose +, -, *, or /.")

