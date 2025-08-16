#Infinite loop

valid = False
while not valid:
    try:
        n = int(input("enter the value :"))
        while n%2 ==0:
            print("bye")
        print("the given value is odd")
        valid = True
    except:
        print("Invalid Input")