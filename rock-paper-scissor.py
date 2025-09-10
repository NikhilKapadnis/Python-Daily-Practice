import random
user_choice=input("enter your move rock , paper or scissor   : ")
valid_choices=["rock","paper","scissors"]
system_choice=random.choice(valid_choices)
if user_choice not in valid_choices:
    print("invalid input ")
else:
    print(f"your choice{user_choice}")
    print(f"system choice{system_choice}")
    if system_choice==user_choice:
        print("Tie")
    elif (system_choice== "rock" and user_choice=="scissor") or (system_choice== "paper" and user_choice=="rock") or\
        (system_choice== "scissor" and user_choice=="paper") :
        print("you loose") 
    else:
        print("you win")        

