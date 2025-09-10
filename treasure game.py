print("welcome to treasure isalnd . your misiion is to find a tresure")
a=input("where do you wanna go left or right ? :").lower()
if a=="left":
    b=input("swim or wait ?: ")
    if b=="swim":
        print("game over")
    elif b=="wait":
        c=input("which door red ? Blue?  or Yellow ? ")
        if c=="yellow":
            print("you win")
        elif c=="red":
            print("Game Over")
        elif c=="blue":
            print("Game over")
elif a=="right":
    print("game over")
else:
    print("invalid input")