# 1) Ek list hai Ek list hai [1, 2, 3, 4]. End me 5 add karo without using append().
list1 = [1, 2, 3, 4]
list1.insert(len(list1) , 5)
print(list1)


# 2) Empty list banao. User se 5 values lo aur list me add karo.
ls = []
for i in range (0 ,5):
    l = input("enter list element :")
    ls.append(l)
print(ls)
# print(type(ls))

# 3) List [10, 20, 40, 50] me 30 ko index 2 par insert karo.
li = [10,20,40,50]
li.insert(2,30)
print(li)


# 4) Two lists ko combine karo without using "+" operator or extend()
list1 =  [1, 2, 3]
li = [10,20,40,50]
# for i in li :
#     list1.append(i)
# print(list1)
cmb = [*list1 , *li]  #combine two list without using "=" operator and extend()
print(cmb)


# 5) List me har string ke aage "Hi_" add karke new list banao.
li = ["Gaurav" , "Jay" ,"Rahul" ,"Kunal",  "Karan"]
new_list = [ ]
for i in li :
    new_list.append("Hi - " + i)
print(new_list)


# 6) List [1, 2, 3] ko 3 times repeat karke new list banao (without using *).
list1 =  [1, 2, 3]
new_list = []
for i in range (0,3):
    for j in list1 :
        new_list.append(j)    
print(new_list)


# 7)   List me sirf unique elements add karo (duplicate add na ho).
list1 =  [1, 2,5,6,4,2,3,1,2,4,8, 3]
new = []
for i in list1 :
    if i not in new :
        new.append(i)
new.sort()
print(new)


# 8) Ek list ke sabhi elements ko dusri list me index-by-index insert karo.
list1 =  [1, 2, 3]
li = [10,20,40,50]
for i in range(len(li)):
    list1.insert(i*2 , li[i])
print(list1)



#  9) Multiple input values (user se space-separated) list me add karo.
data = input("Enter numbers separated by space: ")
numbers = []  
for n in data.split():
    numbers.append(int(n))
print(numbers)



# 10) List me numbers add karte hue ensure karo ki list always sorted rahe.

import random
def NumberAddList():
    data = int(input("How many elements in your list : "))
    numbers = []  
    for i in range(data):
        r = random.randint(1, 100)
        numbers.append(int(r))
    numbers.sort()
    return numbers
print(NumberAddList())




# 11) List me item add karo sirf agar wo even number ho.
def list_add():
    list1 = list(map(int, input("Enter a list = ").split()))
    e_number = []
    for i in range(len(list1)):
        if list1[i] % 2 == 0:
            e_number.append(list1[i])   
    return e_number
print(list_add())

list1 = list(map(int, input("Enter a list = ").split()))
even = [n for n in list1 if n % 2 == 0 ]    
print(even)



# 12)List ke har element me 10 add karke new list banao.
def AddTen_inList():
    list1 = list(map(int, input("Enter a list = ").split()))
    e_number = []
    l = []
    for i in range(len(list1)):
        e_number  = list1[i] + 10 
        l.append(e_number)   
    return l
print(AddTen_inList())





# 13) List of lists me ek new sub-list add karo.
def SubList_Add():
    n = int(input("how many sub-lists? "))
    new_list = []
    for i in range(0 , n) :
        sub_list = list(map(int, input("Enter your list : ").split()))
        new_list.append(sub_list)
    return new_list
print(SubList_Add())



# 14)List me items insert karo jisse output reverse order me ho.

list1 = list(input("Enter list :").split())
n = int(input("How many new elements added to list :-"))
ls = []
for i in range (0 , n):
    newlist = input("Enter item :")
    ls.insert(0,newlist)
print(ls + list1)



# 15)Ek list of numbers hai — positive numbers ko ek list me aur negative numbers ko dusri list me add karo.
ls = list(map(int,input("Enter list numbers :").split()))
even = []
odd= []
for i in range(len(ls ) ):
   if ls[i] >= 0 :
      even.append(ls[i])
   else :
      odd.append(ls[i])
print(even)
print(odd)
      


#  16) Ek list ke elements ko ek nayi list me add karo but index 0 par 0 insert bhi karo.
li = [1 ,2, 3, 4, 5, 6, 7]
new = []
new.insert(0,0)
for i in li:
    new.append(i)
print(new)

 