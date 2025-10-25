try:
    a = int(input("enter your first number:"))
    b = int(input("enter your secound number"))
    print("what kind of operation you would like to perform between additiopn for addition you need to press + \n in case of the subraction you need to press - \n in case of the division you need to press/ \n and in case of multipilication  you need to press *")
    f = input("enter the operation you want to perform:")
    match f:
            case "+":
               print(f"the operation will be {a +b}")
            case "-":
               print(f"the operation will be {a - b}")
            case "/":
               print(f"the operation will be {a / b}")
            case "*":
               print(f"the operation will be {a * b}")
except ZeroDivisionError:
    print("you can not divide zero so chooose another  number.")
except Exception:
   print('enter the correct value of a and b as string can not be operated ')


