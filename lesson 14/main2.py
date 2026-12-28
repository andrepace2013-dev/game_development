password="12345"
guess=0
for i in range(3):
    ansp=input("What is the password?            ")
    if ansp==password:
        print("The password is correct acsess granted.")
    else:
        guess=guess+1
        print("Incorrect password. Acsess denied", 3-guess, "tries remaining")
    if guess==3:
        print("Account locked")