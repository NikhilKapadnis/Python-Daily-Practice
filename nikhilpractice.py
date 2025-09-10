# def sumrec(n,i=1,total=0):
#    if i>n:
#       print(total)            #Recursion
#       return total
#    return sumrec(n,i+1,total+i)


# sumrec(5)


# number,total=5,0
# for i in range(6):   #For loop 
#    total+=i
# print(total)


# number=5
# total=0
# i=0
# while i<=5:   #while loop 
#    total+=i
#    i+=1
# print(total)


# def facto(n,i=1,fact=1):
#    if i>n:
#       print(fact)
#       return fact
#    return facto(n,i+1,fact*i)
# facto(n=6)

def rev(rstring):
   if len(rstring)==0:
      return rstring
   return rev(rstring[1:])+rstring[0]


print(rev("abcd"))

def rev(rstring):
    if len(rstring) == 0:
        return rstring
    return rev(rstring[1:]) + rstring[0]

print(rev("abcd"))   # "dcba"
