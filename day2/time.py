import time 
timestamp = time.strftime('%H:%M:%S')
print(timestamp)
timestampH = time.strftime('%H')
# print(timestampH)
# timestamp = time.strftime('%M')
# print(timestamp)
# timestamp = time.strftime('%S')
# print(timestamp)

if '3' <= timestampH < '6' :
    print("Braham Muhurt")
elif '6' <= timestampH < '12' :
    print("Good Morning")
elif '12' <= timestampH < '17' :
    print("Good Afternoon")
elif '17' <= timestampH < '21' :
    print("Good Night")
elif '21' <= timestampH or timestampH < '3' :
    print("Mid Night")





