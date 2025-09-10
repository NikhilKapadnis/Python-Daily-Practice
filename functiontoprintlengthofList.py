# length=0
# list1=["papaya", "Nasdhik","pune", "mumbai", "Chennai"]
# def Len_list(list):
#     print(len(list1))

# Len_list(list1)


# length=0
# list1=["papaya", "Nasdhik","pune", "mumbai", "Chennai"]
# def show_list(list):
#     for i in list1:
#         print(i , end=" ")

# show_list(list1)

def fact_num(i=1,facto=1, n=5):
    while i<=n:
        facto=i*facto
        i+=1
    print(facto)

fact_num()