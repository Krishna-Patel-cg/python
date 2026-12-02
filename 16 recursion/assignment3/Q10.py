# l="racecar"
# for i in range(len(l)-1):
#     for j in range(len(l)):
#         if l[i]==l[j-1]:
#             print("True")
#             break
#         else:
#             print("False")
#             break

def is_palindrome(s):
    if len(s) <= 1:
        return print("True" )
    if s[0] != s[-1]:
        return print("(False)") 
    return is_palindrome(s[1:-1])
word = "madam"

# print("Palindrome" if is_palindrome(word) else "Not Palindrome")





word = "madam"
rev = ""
for ch in word:
    rev = ch + rev
if word == rev:
    print("Palindrome")
else:
    print("Not Palindrome")





# num = 121
# temp = num
# rev = 0
# for _ in range(len(str(abs(num)))):
#     digit = temp % 10
#     rev = rev * 10 + digit
#     temp //= 10
# print("Palindrome" if num == rev and num >= 0 else "Not a Palindrome")

















# # def is_palindrome(s):
# #     def check(left, right):
# #         if left >= right:
# #             return True
# #         if s[left] != s[right]:
# #             return False
# #         return check(left + 1, right - 1)

# #     return check(0, len(s) - 1)


# # print(is_palindrome("level"))


reversse =""
def palidrome(str,i,j):
    if i<j:
        if str[i]!=str[j]:
            return False
        else:
            return True
        i+=1
        j+=1
        return palindrome(str,i,j)