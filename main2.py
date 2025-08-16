try:
    num1, num2 = eval(input("Enter two numbers separated by a comma: ")(","))
    result = num1 / num2
    print("The result is:", result)
except ZeroDivisionError:
    print("the numbers is divided by 0")
except SyntaxError:
    print("type rhe number seperated by a comma as num1, num2")
except:
    print("An unexpected error occurred.")
else:
    print("no exception")
finally:
    print("however this will statement is executed ")