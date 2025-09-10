# list1=["r","a","c","e","c","a","p"]
# list1_copy=list1.copy()
# list1_copy.reverse()
# print("Palindrome") if list1 == list1_copy else print("not a palindrome")


#take a input for number and print its table ..............##
# n=int(input("enetr the number for the table"))
# i=1
# while i<=10:
#     print(n*i)
#     i+=1
# print("end of the table ")    

nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x=int(input("enter number to be searched"))
i=0
while i<len(nums):
    if nums[i] == x:
        print("matched and found at", i)
    i+=1
else:
    print("not found")
