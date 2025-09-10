print("welcome to tip calculator")
totalbill= float(input("what is the total bill"))
percenttip=float(input("how much tip woud you like to give percentage"))
numberofpeople=int(input("eneter number of people to split the bill between "))
addedtiptotal= totalbill+((totalbill/100) *percenttip)
eachpersonshare= addedtiptotal/numberofpeople
print(f"each person pays{eachpersonshare}")