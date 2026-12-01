def num(n):
    if n<10:
        print(n)
        return 
    return num(n//10)
num(35837)
    