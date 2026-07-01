import random
def check(comp,user):
    if comp == user :
        return 0 
    elif (comp == 0 and user == 1 ):
        return -1
    elif (comp == 1 and user == 2) :
        return -1
    elif (comp == 2 and user == 0):
        return -1
    return 1


comp = random.randint(0,2)
user = int(input("'0 fo Snack , 1 for Water , 2 for Gun' chois any one :"))
print("Computer",comp)
print("You",user)
scor = check(comp,user)
if (scor == 0) :
    print('Match is tai')
elif (scor == -1):
    print('You loss')
else :
    print('Yuo won')







 


