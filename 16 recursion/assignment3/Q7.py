def check(n):
    if n<8:
        return
    if n%10==8:
        print("True")
        return
    else:
        print("NO")
        return check(n//10)
check(2823)

