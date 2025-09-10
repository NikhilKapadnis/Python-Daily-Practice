def sumnumber(number=5,i=0,total=0):
    if i>number:
        print(total)
        return total
    return sumnumber(number,i+1,total+i)
sumnumber()