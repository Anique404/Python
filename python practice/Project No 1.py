import random
def game(you, comp):
    if you == comp:
        return None
    elif comp == 'r':
        if you == 'p':
            return True
        elif you == 's':
            return False
    elif comp == 'p':
        if you == 'r':
            return False
        elif you == 's':
            return True
    elif comp == 's':
        if you == 'p':
            return False
        elif you == 'r':
            return True

you=input("yours turn : Rock(r),Paper(p) and Seaser(s) :")

print("computer turn : Rock(r),Paper(p) and Seaser(s) :")
randNo=random.randint(1,3)
if randNo==1:
    comp='r'
elif randNo == 2:
        comp = 'p'
elif randNo == 3:
        comp = 's'

a=game(you,comp)

print((f"computer choose {comp}"))
print((f"you choose {you}"))

if a==None :
    print(" Its a tie")
elif a==True :
    print("You Win")
else:
    print("You loss")