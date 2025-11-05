import random
RandomNo=random.randint(1,5)

userguess=None
guess=0

while (RandomNo!=userguess):
        userguess=int(input("Choose a number from 1 to 5 ="))
        print("Computer choose a number=",RandomNo)
        guess+=1

        if (userguess==RandomNo):
             print("You win")
             print("you won by ",guess,"guesses")
        else:
             print("you loss")

