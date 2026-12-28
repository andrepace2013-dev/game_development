num1=int(input("Please enter a number.           "))
num2=int(input("Please enter a another number.           "))

def addition():
    print("\n", num1+num2)
def subtraction():
    print("\n", num1-num2)
def multiplication():
    print("\n", num1*num2)
def division():
    print("\n", num1/num2)

math=int(input("Press 1 for addition. \n Press 2 for subtraction. \n Press 3 for multiplication. \n Press 4 for division \n Press 5 to end program. \n\n"))

if math == 1:
    addition()
elif math == 2:
    subtraction()
elif math == 3:
    multiplication()
elif math == 4:
    division()
elif math == 5:
    print("Ending program.")
else:
    print("Invalid input")