# # ----------------------------------  append (add last indexing) ------------------------

# numbers = [10, 20, 30]
# numbers.append(40)      
# print(numbers)        #[10, 20, 30, 40]

# numbers = [10, 20]
# numbers.append([30, 40])
# print(numbers)              #[10, 20, [30, 40]]


# # -------------------------------------- insert (add at specific indexing) ------------------------

# numbers = [10, 20, 30]
# numbers.insert(2,25)
# print(numbers)            #[10, 20, 25, 30]

# # ------------------------------- extend (add multiple values at last indexing) ------------------------
numbers = [10,20,30,40]
numbers.extend([50,60,70])
print(numbers)


# # ------------------------------------ remove (remove specific value) ------------------------

# numbers = [10,20,30,40]
# numbers.remove(30)
# print(numbers)


# # ---------------------------------- pop (remove specific index value) ------------------------

# numbers = [10, 20, 30, 40,50,60,70]

# last_value = numbers.pop()
# print(last_value)  # 40
# print(numbers)     # [10, 20, 30]

# removed_value = numbers.pop(1)
# print(removed_value)  # 20
# print(numbers)        # [10, 30]


# # ----------------------------- delete (remove specific index value) ------------------------       
# numbers = [10, 20, 30, 40,50,60,70]
# del numbers[0:len(numbers)]
# print(numbers)



# # --------------------------------------- clear (remove all values) ------------------------
# numbers = [10, 20, 30]
# numbers.clear()
# print(numbers)


# -------------------------------------- index (find index of specific value) ------------------------

# nums=[10,20,30,40,50,50,70]
# print(nums.index(30))

# # ------------------------------------------------ count (count specific value) ------------------------

# nums=[10,20,30,20,40,50,20,34,20]
# print(nums.count(20))


# # ----------------------------------- sort (sort values in ascending order) ------------------------


# nums=[10,20,30,20,40,50,20,34,20,30]
# nums.sort()
# print(nums)

# # ------------------------------------ reverse (sort values in descending order) ------------------------


# nums=[10,20,30,20,40,50,20,34,20,30]
# nums.reverse()
# print(nums)


# -------------------------------  shallow copy -------------------------

# import copy
# numbers=[30,20,[10,40],50]
# newlist=numbers.copy()
# print(newlist)
# newlist[1]=70
# print(newlist)
# newlist[2][0]=60
# print(newlist)

# [30, 20, [10, 40], 50]
# [30, 70, [10, 40], 50]
# [30, 70, [60, 40], 50]

# ------------------------------------ deepcopy  -------------------------------

# import copy
# numbers=[30,20,[10,40],50]
# newlist=copy.deepcopy(numbers)
# print(newlist)
# newlist[1]=70
# print(newlist)
# newlist[2][0]=60
# print(newlist)