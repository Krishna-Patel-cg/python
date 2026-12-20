# nums = [2,7,11,15]
# for i in range(0,len(nums)):
#     for j in range(0,len(nums)):
#         print(i,j)
#         if nums[i]+nums[j]==9:
#             print(i,j)



# class Solution(object):
#     def twoSum(self, nums, target):
#         """
#         :type nums: List[int]
#         :type target: int
#         :rtype: List[int]
#         """
# nums=[2,3,6,7,9]
# for i in range(0,len(nums)):
#     for j in range(i+1,len(nums)):
#         if nums[i]+nums[j]==13:
#             print([i,j])


# def show(n):
#     if n==0:
#         print("End")
#         return
#     print("Start",n)
#     show(n-1)
#     print("Back",n)
# show(2)



# def addTwoNumber(l1,l2):
#     for i in range(0,len(l2)):
#       add=l1[i]
#       sum=l2[i]
#     print(add+sum,end="")
# addTwoNumber(l1=[2,4,3],l2=[5,6,4])





# Symbol =["I",'V','X','L','C','D','M']
# value = [1,5,10,50,100,500,1000]
# for i in range(len(Symbol)):
#     print(value[i]+ value[i])
    
# price =[7,1,5,3,6,4]
# for i in range(len(price)):
#     for j in range(i+1,len(price)):
#         if price[j]-price[i]>0 and (price[j]-price[i]<price[j]):
#             print(price[j]-price[i])
#             break
#         else:
#             print(0)
#             break


# price =[1,2,3,1]
# for i in range(0,len(price)):
#     for j in range(0,len(price)+1):
#         if price[i]==price[j]:
#             print(price[i]==price[j])
#             break
#         else:
#             print(0)
#             break
            



# l= [2,4,3]
# l1=[5,6,4]
# l2=[]
# for i in range(len(l)):
#     for j in range(len(l1)):
#         if i==j:
#            l2.append(l[i]+l1[j])
# print(l2)
        # s=l[i]+l1[j-2]
        # print(l2.append[2])


# l1= [2,4,3]
# l2=[5,6,4]
# l1.reverse()
# l2.reverse()
# add=0
# sum=0
# add2=0
# for i in range(len(l1)):
#     add=add*10+l1[i]
#     sum=sum*10+l2[i]
#     add1=(add2)%10
#     add2=(add+sum)//10
#     print(add1)
# # print(add+sum)

# ---------------------------------------- 2 -----------------------------   

# l1 = [2, 4, 3]
# l2 = [5, 6, 4]
# l1.reverse()
# l2.reverse()
# num1 = 0
# for i in l1:
#     num1 = num1 * 10 + i
# num2 = 0
# for i in l2:
#     num2 = num2 * 10 + i
# total = num1 + num2
# result = []
# if total == 0:
#     result = [0]
# else:
#     while total > 0:
#         result.append(total % 10)
#         total //= 10

# print(result)


# ------------------------------------------------------------------------

# n="3"
# l=[]
# for i in range(len(n)):
#     print(i)
#     if i%3==0:
#         print("Fizz")
#     elif i%5==0:
#         print("Buzz")
    

# num = int(input("enter your number: "))
# count = 0
# for i in range(2,num):
#     if num%i ==0:
#         count += 1
#         print(num)
# if count == 0:
#     print("prime number")
# else:
#     print("not a prime number")

# num = int(input("Enter a number: "))
# if num > 1:
#     for i in range(2, num):
#         if (num % i) == 0:
#             print("is not a prime number")
#             break
#     else:
#         print( "is a prime number")
# else:
#     print("is not a prime number")




# def is_prime_recursive(n, divisor=2):
#     if n <= 1:
#         return False
#     if divisor * divisor > n:
#         return True
#     if n % divisor == 0:
#         return False
#     return is_prime_recursive(n, divisor + 1)
# is_prime_recursive(19,2)

                                               
# num = 29
# if is_prime_recursive(num):
#     print("ek Prime number hai.")
# else:
#     print("ek Prime number nahi hai.")



# list1 = [1,2,4]
# list2 = [1,3,4]
# for i in list2:
#     list.extend(list2[i])
# print(list1)


# for num in range(2,21):
#     for i in range(2,num):
#         if num%i==0: 
#             break
#     else:
#         print(num,end=" ")


# n=5
# sum=1
# for i in range(n+1):
#     if i==0 or i==1:
#         print("1")
#     else:
#         sum*=i
# print(sum)
# number=145


# def factorial(d):
#     if d == 0 or d == 1:
#         return 1
#     return d * factorial(d - 1)
# def strong(num):
#     if num < 0:
#         return False
#     total = 0
#     temp = num
#     while temp > 0:
#         digit = temp % 10
#         total += factorial(digit)
#         temp = temp//10
#     return total == num


# print(strong(145)) 
# print(strong(6)) 

def facc(last):
    if last==0 or last==1:
      return 1
    return facc(last)+facc(last-1)
def fac(n):
    total=0
    while n==0:
       last=n%10
       total+=fac(last)
       n=n//10
    return total==n
print(fac(145))      

