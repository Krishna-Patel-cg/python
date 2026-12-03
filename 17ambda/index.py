# square = lambda number:number*number
# print(square(5))

# add= lambda a,b :a+b
# print(add(2,3))

# # greater = lambda a,b,c :a if a>b elif b
# # print(greater(30,40))


# check = lambda a : "POsitive " if a>0 else "Negative" if  a<0 else "Zero"
# print(check(5))


# check = lambda a : "Pass " if a>35 and a<=100 else "A" if  a>90 and a<=100 else "B" if  a>75 and a<=100 else "Fail"
# print(check(96))





words = ["apple", "kiwi", "banana", "fig","263t","papaya"]
result = sorted(words, key=lambda fruits: len(fruits))
print(result)



words = ["apple", "kiwi","papaya", "banana", "fig","263t"]
result = sorted(words,key= lambda fruit: len(fruit),reverse=True)
print(result)