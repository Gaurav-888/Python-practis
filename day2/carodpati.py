# create a program capable of display quastions like to a KBC .
# use list data type to store the quastions and there correct answers.
# Display the final amount the persoin is tacking home after playing the game .


# amount = {1 : 5000 , 2 :15000 , 3 : 30000 , 9 : 60000 , 5 : 200000 , 6 : 300000 , 7 : 10000000}

que = [  ["who is indias prime minister ?" ,  "Narendra Modi"  , "Rahul Gandhi"  , "Lalu Yadav"  , "Virak Kohli" , 1] , 
["Which city is pink city ?"  , "Llitpur"  , "Chhatarpur"  , "Jaipur"  , "Betul", 3] ,
["Loard Shiv Dhanush Name ?"  , "Komodi"  , "Pinak"  , "Gandiv"  , "Vijay", 2] ,
["Who is kashi's king ?"  , "Vishnu"  , "Ram"  , "Hanuman"  , "Shiv" , 4] ,
["Where is golden tample?"  , "Amratsar"  , "Bahopal"  , "Jhanshi"  , "Jabalpur" , 1] ,
["where is tajmahal ?"  , "Delhi"  , "Panjab"  , "Hariyana"  , "Agara" ,4] ,
["who is Krishana lover ?"  , "Radha"  , "Rukmani"  , "Jamvati"  , "Styabhama" , 1] 
]

amount =  [5000 ,15000 , 30000 , 60000 , 200000 , 300000 , 10000000]
money  = 0 
for i in range (0 , len(que)):
    qs = que[i]
    print(f"Quastion For Rs. {amount[i]}.")
    print(f"1. {qs[1]}    2. {qs[2]}  \n3. {qs[3]}    4. {qs[4]}")
    reply = int(input("Enter you answer :-"))
    if (reply == qs[-1]) :
        print(f"Your Answer is Correct , You have won Rs. {amount[i]} ")
        if (i == 2 ):
            money = 30000
        elif (i == 4):
            money = 200000
        elif (i == 6):
            money = 10000000
    else :
        print("Wrong Answer.")
        break
print(f'You take home money is Rs. {money}')
   








