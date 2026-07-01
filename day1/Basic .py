#Add two numbers
num1 = int(input ( "Enter a  number :"))
num2 = int(input ("Enter a  number :"))
print(num1 + num2)


# Maximum of two numbers
n1 = int(input("enter avalue :"))
n2 = int(input("enter avalue :"))
if n1 >= n2 :
    print(n1 , "Maximum")
else : print(n2  , "Maximum")
# Using max , min function
# print(max(n1,n2))
# print(min(n1,n2))


# # Factorial of a number
# import math 
num = int(input("enter find factorial :"))
# # using math.factorial(num)
# print(math.factorial(num))
fact = 1
for i in range (1 ,num +1) :
    fact = fact * i 
print(fact)


# Fint simple interest 
p = int(input('Enter your capital :')) # Principal
r = int(input('Enter your rate of interest :')) # Rate
t = int(input('Enter your time in year :'))#Time
si = (p*r*t)/ 100   # find simple interest
print("Simple interest :" , si) 
print("total amount :" , si + p)  #give to total amount to pay in years 


# Find compound interest
p = int(input('Enter your capital :')) # Principal
r = int(input('Enter your rate of interest :')) # Rate
t = int(input('Enter your time in year :'))#Time
amt = p * pow(( 1 + r / 100) , t)
ci = amt - p
print(ci)


# Check Armstrong Number 
num = int(input("Enter a number :"))
l = len(str(num))
n = int(num)
arm = 0
# for i in range(l):
while n > 0 :
        r = n % 10
        n = n // 10 
        q = pow(r , l)
        arm = q + arm
if arm == num :
    print(f"this number {num} is Armstrong Number")
else : print(f"this number {num} not Armstrong Number")


# Find area of a circle
r = int(input("enter a circle radius :"))
area = 3.14 * (r**2)
print(area)


# Print all Prime numbers in an Interval
num = int(input("enter number :"))
flage = False
if num == 0 or num == 1 :
    print("number is not prime")  
elif num > 1 :
    for i in range (2 , num):
        if num % i != 0 : flage = True
        break
if flage :
      print("number is not prime")  
else  : print("number is  prime")  

n1 = int(input("enter number "))
n2 = int(input("enter number "))

for i in range (n1 , n2 + 1):
    if i > 1 :
        for j in range (2 , int(i ** 0.5)+1):
            if i % j  == 0  :
               break
        else :
            print(i)









# Check whether a number is Prime or not
num = int(input("enter a number :"))
flage = False
if num == 0 or num == 1 :
    print("number is not prime")
elif num > 1 :
    for i in range (2 , num):
        if (num % i) == 0 :
            flage = True
if flage :
    print("this number is prime")
else : print("this number not prime")



# Check if a given number is Fibonacci number?
num  = int(input("Enter a number :"))
f  = 0 
for i in range (0, num +1):
    f = f + i 
print(f)


# Nth multiple of a number in Fibonacci Series
num = int(input('Enter a number :'))
f = 0 
m = 1 
for i in range (1 , num+1):
    f = f + i
    m = m * f
print(m)
print(f)

# Print ASCII Value of a character
ch = input("ente only single character :")
# if ch .isdigit :  
#     print(chr(int(ch)))
print(ord(ch))


# Sum of squares of first n natural numbers
num = int(input("enter number :"))
sum = 0 
# l = []
d = {"number" : "squar"}
for i in range(1 , num+1):
    sq = i ** 2 
    sum += sq 
    # l.append(sq)
    d[i] = sq
# print(l)
print(d)
print(sum)


# Cube sum of first n natural numbers
num = int(input("enter number :"))
sum = 0 
d = {"number" : "cube"}
for i in range(1 , num+1):
    cb = i ** 3 
    sum += cb 
    d[i] = cb
print(d)
print(sum)