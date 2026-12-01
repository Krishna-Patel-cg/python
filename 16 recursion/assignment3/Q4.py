count=0
def num(k):
    global count
    if k==0:
        return 
    n=k%10
    if n%5==0 and n !=0:
        count+=1
    num(k//10)
num(525254568545)
print(count)