print("---SIMPLE CALCULATOR---")
n1=float(input("Enter First Number:"))
n2=float(input("Enter Second Number:"))
operation=input("Enter operation(+,-,*,/):")
if operation=="+":
    result=n1+n2
    print("Result:",result)
elif operation=="-":
    result=n1-n2
    print("Result:",result)
elif operation=="*":
     result=n1*n2
     print("Result:",result)
elif operation=="/":
    if n2!=0:
         result=n1/n2
         print("Result:",result)
    else:
          print("Division By Zero Not Allowed")
else:
    print("Invalid Operation!")
