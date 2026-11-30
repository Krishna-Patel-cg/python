# limit=0
add=0
def positive(n):
    global add
    if n==8:
        return
    if n%2!=0:
       add+=n
    return positive(n+1)
positive(1)
print(add)