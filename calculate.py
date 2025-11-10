num1=int(input("enter the first number"))
num2=int(input("enter the second number"))
num3=int(input("enter the third number"))

if num1>num2>num3:
    print(f"{num1} is greater than {num2}")
    print(f"{num2} is greater than {num3}")
    print(f"{num3} is greater than {num1}")

elif num1<num2>num3:
    print(f"{num1} is greater than {num2}")
    print(f"{num2} is greater than {num3}")
    print(f"{num3} is greater than {num1}")

else:
    print(f"{num1} is greater than {num2}")
    print(f"{num2} is greater than {num3} ")
    print(f"{num3} is greater than {num1}")