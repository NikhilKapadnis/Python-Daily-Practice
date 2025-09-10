# def show(n):
#     if n==0:
#         return
#     print(n)
#     show(n-1)
#     print("end")
# show(5)



# def factorialnum(n,i=1,factorial=1):
#     if i>n:
#         print(factorial)
#         return
#     factorialnum(n,i+1,factorial*i)
# factorialnum(5)

def fact(n):
    if n == 1 or n == 0:
        return 1
    return fact(n-1) * n

print(fact(5))
