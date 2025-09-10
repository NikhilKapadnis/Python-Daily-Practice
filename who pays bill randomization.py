import random
friends=["Nikhil","devesh" , "prince","aditya","vishal"]
family=["Prajata" , "suresh" , "Aai ", "papa"]
a=random.choice(friends) #choice just randomly takes any of the choice from the list 
'''print(a)

b=random.randint(0,4)
print(friends[b]) #this is using random int

print(len(friends))
print(friends[7])

g=len(friends)
print(friends[g])'''
nested_new_list=[friends,family]
print(nested_new_list)