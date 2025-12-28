num=int(input("enter a number you want to power: "))
pow=int(input("enter your power: "))
result=1
for i in range(pow):
    result=num*result

print("your new number is", result)