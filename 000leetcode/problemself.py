# ne=0
# def rev(n):
#     if n<10:
#         return n
#     ne=((n*10)+n%10)
#     print(ne)
#     return rev(n//10)  
# rev(9042)

# ------------------------------------------- number inverse ----------------
# def rev(n, acc=0):
#     if n == 0:
#         return acc
#     return rev(n // 10, acc * 10 + (n % 10))
# result = rev(9042)
# print(result)

# --------------------------------------------- Pallidrom number  ---------------

# def palindrome(n, p=0, orig=None):
#     if orig is None:
#         orig = n
#     if n == 0:
#         if orig == p:
#             print("PPPP")
#         else:
#             print("KKKJI")
#         return p
#     return palindrome(n // 10, p * 10 + (n % 10), orig)
# palindrome(212212)

# # ------------------------------------------- Pallidrom string --------------------

# def pall(s):
#     left=0
#     right=len(s)-1
#     while left < right:
#         if s[left]!=s[right]:
#             return False
#         left+=1
#         right-=1
#     return True
# print(pall("madam"))

# --------------------------------  Fibonacci number   -------------------------------
# n = 19
# a, b = 0, 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# a=0
# b=1
# def fab(n):
#     global a,b
#     if n<0:
#          return
#     k=a,b=b=b,a+b
#     print(a)
#     return fab(k)
# fab(6)

# ===============================  perfect number ============================
# sum=0
# n=496
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
#         # print(sum)
#         if sum==n:
#             print(sum)
#             print("True")


# sum=1
# n=14
# for i in range(1,n):
#     if n%i==0:
#         sum*=i
#         # print(sum)
#         if sum==n:
#             print(sum)
#             print("True")

# # ===============   LCM and HCF  ==============================================================

# def HL(a, b):
#     orig_a, orig_b = a, b
#     while b != 0:
#         a, b = b, a % b
#     hcf = a
#     lcm = (orig_a // hcf)*orig_b
#     print(hcf,lcm)
#     return hcf, lcm
# print(HL(25, 18))

# vowel=0
# consonant=0
# name="Krishna"
# for i in name:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#        vowel+=1
#     else:
#         consonant+=1
# print("Vowel =>",vowel,"Consonant =>",consonant)

# ---------------------  fibbonacci number  ----------------

def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(7))

# -----------------------    fibbonacci series  ----------------------------

def fibonacci_list(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]

    seq = fibonacci_list(n - 1)
    seq.append(seq[-1] + seq[-2])
    return seq
print(fibonacci_list(8))