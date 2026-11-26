import math

## make numbers floats - they come in as strings (no value)

num1 = input("insert first number: ")
operator = input("+,-,*,/: ")
num2 = input("insert second number: ")

num1 = float(num1)
num2 = float(num2)

## don't forget - if functions don't add print because it won't store a value

if operator == '+':
    result=num1+num2 
elif operator == '-':
   result=num1-num2
elif operator == '*':
    result=num1*num2
elif operator == '/':
    result=num1/num2
else:
    result=print("invalid")


print(num1, operator, num2, '=', result)