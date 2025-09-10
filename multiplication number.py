# number=8
# i=1
# while i<=10:
#     table=number*i
#     i+=1
#     print(table)            #multiplication table of any number



number=99876567833
count=0
while number>0:
    number//=10
    count+=1
print(count)