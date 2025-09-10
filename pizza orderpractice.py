print("welcome to pizza shop")
bill=0
size =input("what size pizza you need - S , M , L : ").strip().lower()


if size =="s":
    bill=15
elif size=="m":
    bill=20
elif size=="l":
    bill=25
else:
    print("invalid input try again ")
peppo = input("do you want and extra pepperoni? Y/N:").strip().lower()
if peppo=="y":
    bill=bill+3
cheese = input ("do you need an extra cheese Y/N :  ").strip().lower()
if cheese=="y":
    bill=bill+4
print(f"your final bill is{bill}")
