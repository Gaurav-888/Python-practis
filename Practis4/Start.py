# Reverse a string without using slicing
    # str1 = "gaurav"
    # r = " "
    # for i in str1 :
    #     r = i + r 
    # print(r)

#shuffle string 
    # import random
    # li = [1,2,3,4,5,6,7]
    # random.shuffle(li)
    # print(li)




# Count vowels, consonants, digits, and spaces in a string.
    # str1 = "Gaurav Sonare number is 8878487132"
    # str1 = sorted(str1.lower())
    # print(str1)
    # vwl  = 0
    # con = 0
    # dig = 0
    # spc= 0 
    # vw = " "
    # cn = " "
    # dg = " "
    # v = "aeiou"
    # for i in str1 :
    #     if i .isalpha() :
    #         if i in v :              
    #             vwl = vwl + 1 
    #         else :              
    #             con = con + 1 
    #     elif i .isdigit() :          
    #         dig = dig + 1
    #     else :
    #         spc = spc + 1
    # print(vw,vwl)        
    # print(cn,con)        
    # print(dg,dig)        
    # print(spc)        
        




# Check if a number is a palindrome.
    # num1 = 123432
    # num2 = num1
    # ram = 0
    # i = 0
    # while num1 > 0:
    #     rem = num1 % 10 
    #     ram = (ram * 10) + rem
    #     num1 = num1//10
    #     i =i + 1
    # if num2 == ram :
    #     print(num2," is not Pallindrome")
    # else :
    #     print("It is not Pallindrome")


# Find factorial of a number using a loop.
    #     # import math 
    # num = 5
    # fact = 1
    #     # num = math.factorial(num)
    #     # print(num)
    # for i in range (1,num+1):
    #     fact = fact * i
    # print(fact)


# Find maximum and minimum in a list (no max/min function)
    # li = [1,2,3,4,5,2,7,6,8]
    # li = sorted(li)
    # print(li)
    # r = []
    # for i in range(0 , len(li)) :
    #     if i not in r :
    #           r.append(li[i]) 
    # print(r)
    # print("Maximum is :-",r[-1])
    # print("Minimum is :-",r[0])



# Remove duplicates from a list while preserving order.

# li =  [8,5,4,8,7,6,9,5]

# r = []
# l = len(li)
# print(l)
# for i in li:
#     if i not in r :
#         r.append(i)
# print(r)
# print(type(r))
    # arr = [1,2,3,2,1,4,7,9,8,0,2,3]
    # seen = set()
    # result = []
    # for x in arr:
    #     if x not in seen:
    #         result.append(x)
    #         seen.add(x)
    # print(result)
    # print(type(result))



#Convert a string like "a3b2c1" into "aaabbc".
def convert(str1) :
    str1 = input("enter :")
    r = " "
    i = 0 
    while i < len(str1) :
        char = str1[i]
        caunt = " "
        i += 1 
        while i < len(str1) and str1[i].isdigit():
            caunt = str1[i]
            i += 1 
            r += char * int(caunt)
    return r
print(convert(0))




