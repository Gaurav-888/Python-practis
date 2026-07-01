# import re #regics librari

# e = r"^ [a-z] + [\._]?[a-z 0-9] + @\w +\.\w{2,3}$"    

# user = input("Enter your Email ID :")

# if re.search(e , user)  :
#     print('Good, Right Email')
# else :
#     print("Wrong Email")






import re  # regex library

e = r'^[a-z]+[\._]?[a-z0-9]+@\w+\.\w{2,3}$'

user = input("Enter your Email ID: ")

if re.search(e, user):
    print('Good, Right Email')
else:
    print("Wrong Email")
