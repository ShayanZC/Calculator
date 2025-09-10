num1=int(input("Enter num2:"))
operator=input("Enter operator:")
num2=int(input("Enter num2:"))
if(operator=="+"):
    print(num1+num2)
elif(operator=="-"):
    print(num1-num2)
elif(operator=="*"):
    print(num1*num2)
elif(operator=="/"):
    print(num1/num2)
    if(num2==0):
        print("wrong.num2 is zero.")
else:
    print("please enter true operator")
