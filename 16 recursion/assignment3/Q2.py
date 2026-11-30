# def positive(n):
#     if n==0:
#         return
#     if n%2==0:
#        print(n)
#     return positive(n-1)
# positive(10)

# 10
# 8
# 6
# 4
# 2


def positive(n):
    if n==19:
        return
    if n%2==0:
        print(n,end=" ")
    return positive(n+1)
positive(1)