import random

bobwins=0
wins=0
print("Welcome to rock paper scissores. First to 3 rounds win. Againts Ai Bob.")

while True:
    if bobwins < 3 and wins < 3:
        user=int(input("\n1 - rock, 2 - paper, 3 - scissores.         "))
        if user==1:
            rn=random.randint(1,3)
            if rn==1:
                print("\nAi Bob picked rock. Its a draw (no points). ")
            elif rn==2:
                print("\nAi Bob picked paper. Bob wins (Bob gets a point). ")
                bobwins=bobwins+1
            elif rn==3:
                print("\nAi Bob picked scissores. You win (You get a point). ")
                wins=wins+1
            else:
                print("\n")
                for i in range(10):
                    print("Ai Bob is having a technical error please stand by.(THIS IS NOT POSSIBLE PLEASE SEEK HELP)")
            print("\nYou have ", wins , ".  Ai Bob has", bobwins , "." )
        elif user==2:
            rn=random.randint(1,3)
            if rn==1:
                print("\nAi Bob picked rock. You win (You get a point). ")
                wins=wins+1
            elif rn==2:
                print("\nAi Bob picked paper. Its a draw (no points). ")
            elif rn==3:
                print("\nAi Bob picked scissores. Bob wins (Bob gets a point). ")
                bobwins=bobwins+1
            else:
                print("\n")
                for i in range(10):
                    print("Ai Bob is having a technical error please stand by.(THIS IS NOT POSSIBLE PLEASE SEEK HELP)")
            print("\nYou have ", wins , ".  Ai Bob has", bobwins , "." )
        elif user==3:
            rn=random.randint(1,3)
            if rn==1:
                print("\nAi Bob picked rock. Bob wins (Bob gets a point). ")
                bobwins=bobwins+1
            elif rn==2:
                print("\nAi Bob picked paper. You win (You get a point). ")
                wins=wins+1
            elif rn==3:
                print("\nAi Bob picked scissores. Its a draw (no points). ")
            else:
                print("\n")
                for i in range(10):
                    print("Ai Bob is having a technical error please stand by.(THIS IS NOT POSSIBLE PLEASE SEEK HELP)")
            print("\nYou have ", wins , ".  Ai Bob has", bobwins , "." )
        else:
            print("\nNot a correct option please pick again")
    elif bobwins==3:
        print("\nAi bob has won by", bobwins ,"POINTS")
    elif wins==3:
            print("\nYou have won by", wins ,"POINTS")
    else:
        print("\n")
        for i in range(10):
            print("The game is broken. (THIS IS NOT POSSIBLE PLEASE SEEK HELP)")