import random

rn=random.randint(1,100)

while True:
    num=int(input("Pick a number beetwen 1 and 100.         "))
    if num<rn:
        print("higher")
    elif num>rn:
        print("Lower")
    elif num==rn:
        print("YOU WON!!!")
        break
    else:
        print("READ THE QUESTION BEETWEN 1 AND 100!!!")