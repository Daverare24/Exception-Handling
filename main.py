# value error

try:
    n = int(input("Enter a value: "))
    print ("The value is:", n)
except ValueError as ex:
    print("Error Occured:", ex)