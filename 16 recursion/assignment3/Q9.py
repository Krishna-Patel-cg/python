# count=0
# def len(s):
#     global count
#     if s == "":
#         return 0
#     if s.len()==chr(97) or chr(101) or chr(105) or chr(111) or chr(117):
#       count+=1
#     print(s)
#     return 1 + len(s[0+count:1+count])
# len("Coding")
# print(count)


# count =0
# def vowel(v):
#     global count
#     if v=="":
#         return 0
    
#     count+=1
#     if (v[vowel(v[1+count:count])]==chr(111) or chr(117) or chr(97)):
#         return
#     print(v[vowel(v[1+count:count])])
#     return vowel(v[1:])
# vowel("codiueng")
# print(count)





count =0
def vowel(v):
    global count
    if v=="":
        return 0

    if (v[vowel(v[1+count:])])=="e" or "o" or "i":
       count+=1
    
    # print(count)
    # print(v[0:count])
    print(v[vowel(v[0+count:count])])
    return vowel(v[1:])
vowel("coeiodiung")
print(count)
