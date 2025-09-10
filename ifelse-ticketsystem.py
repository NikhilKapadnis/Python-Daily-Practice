print("welcome to ticet counter for the ride")
height= int(input("enter your height in cm"))
photo=3
fare=0
if height>=120:
    age=int(input("enter your age"))
    if age>=45 and age<=55:
        fare=0
        print("you get a free ride")
    elif age>=18:
        fare=12
    elif age>=12 and age<18:
        fare=7
    elif age<12:
        fare=5
    a=input("do you want a photo  if so extra 3 dollars yfor yes n for no ").strip().lower()
    if a==("y"):
        print(f"you can ride and your fare is {fare+photo}")
    elif a==("n"):
        print(f"you can ride and your fare is {fare}")
    
else:
    print("you cannot ride come back later")
