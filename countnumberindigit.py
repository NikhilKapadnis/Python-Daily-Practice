x=998876537322345   #converting just into string and then calculatoing length of that string 
z=len(str(x))
print(z)

x=99887653732234599
count=0
while x>0:
    x//=10
    count+=1
print(count)
