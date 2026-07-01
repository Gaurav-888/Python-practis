#1) Check if two strings are anagrams of each other.
        # def Annagram (str1 , str2):
        #     # str1 = "Lisent"
        #     # str2 = "silent"
        #     str1 = sorted(str1.lower())

        #     str2 = sorted(str2.lower()) 
        #     if str1 == str2 :
        #         return "yes"
        #     else :
        #         return "no"

        # print(Annagram("Lien", "silen"))




#2) Count how many vowels, consonants, digits, and symbols are in a string.
# def String_chack(str1):
#             str1 = str(input("Enter a String :"))
#             str1 = sorted(str1.lower())
#             print(str1 )
#             v = 'aeiou'
#             dgt = 0
#             vwl = 0 
#             cst = 0 
#             sym = 0
#             for i in str1:
#                 if i.isalpha() :
#                     if i in v :
#                          vwl = vwl + 1 
#                     else :
#                          cst = cst + 1 
#                 elif i.isdigit() :
#                     dgt = dgt + 1 
#                 elif  i != " " :
#                     sym = sym + 1
                
#             print(vwl , "Vowels in string")
#             print(cst , 'Consonent in string')
#             print(dgt, 'Digits in string')
#             print(sym , 'Symboles in string')
# print(String_chack(0))





#3) Reverse every second word in a given sentence.
        # def reverse_word(snt):
        #     snt = "Hey I'm Gaurav Sonare"
        #     wdr = snt.split()
        #     r = []
        #     for i in range(len(wdr)) :
        #         if i % 2 == 0 :
        #             r.append(wdr[i][::-1])
        #         else :
        #             r.append(wdr[i])
        #     return ' '.join(r)
        
        # print(reverse_word("Hello iam gaurav and how are you")) 




#4) Remove all duplicate characters from a string without using sets.
        # text = str(input("enter a text :"))
        # rev = ''
        # for i in  text :
        #     if i not in rev :
        #         rev += i
        # print(rev)


 

#5) Find the first non-repeating character in a string.
        # def non_repeating_char(str1):
        # ..........................................
        # str1  = str(input("enter a number :"))
        # c_count = {}
        # for i in str1 :
        #     if i in c_count :
        #         c_count[i] += 1 
        #     else :
        #         c_count[i] = 1
        # for i in str1:
        #     if c_count[i] == 1 :
        #         print(i)
        # ...................................................
                # return i 
        #return None 
        # print(non_repeating_char(0))  




# 6)Convert a string like "a3b2c1 " into "aaabbc"
        # # def convert_string(str1):
        # str1 = "a3b2c1"
        # r = ''
        # i = 0
        # while i < len(str1):
        #      char = str1[i]
        #      i += 1
        #      count = ''
        #      while i < len(str1) and str1[i].isdigit():
        #             count += str1[i]
        #             i += 1
        #      r += char * int(count)
        #      return r
        # print(r)
        # # print(convert_string(0))
        




# 7)Find the second largest and second smallest number in a list.
        # def second_largest_smallest(str1):
        #         str1 = "45275233336998541256333333332225874"
        #         str1 = sorted(str1)
        #         rev = ""
        #         for i in str1:
        #                 if i not in rev :
        #                  rev += i  
        #         return rev[1] , rev[-2]
        # print(second_largest_smallest(0))





#8)      Rearrange a list so that even numbers come first, followed by odd numbers.


