# Welcome 

op = ['+' , '-' , '*' , '/' ,'%' , '//' ]

n1 = int(input("enter first number :"))
n2 = int(input("enter second number :"))
# print('you can find divisio answer to integer , then use "//"')
opt = input("Which operation to be perform ? ")

if opt == '+' :
    sum = n1 + n2
    print(sum) 
elif opt == '-':
    sub = n1 - n2 
    print(sub)
elif opt == '*':
    mlt = n1 * n2 
    print(mlt)
elif opt == '/' :
     div = n1 / n2 
     print(div)
elif opt == '%' :
    rem = n1 % n2 
    print(rem)
elif opt == '//' :
    i = n1 // n2 
    print(i)
else : print ("invailid operation")





