# x=99987657867
# rev=0
# while x>0:
#     digit=x%10  #get last digit
#     rev=rev*10+digit
#     x//=10   #drop last digit
# print(rev)



x=99987657867
y=str(x)
revnum=y[::-1]
print(revnum)