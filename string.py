# name = "prashant" 
# print(name[0]) # p
# print(name[1])
# print(name[-1])
# # print(name[15])
# print(name[0:5])
# print(name[1:])
# print(name[1:8:2])
# print(name[:5])

# print(name[::-1]) # reverse the string


# s ="Python are High level programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

# name = "prashant"
# sal = 5000
# age = 20

# print("{} sal is {} age is {}".format(name, sal, age))

# print("{0} sal is {1} age is {2}".format(name, sal, age))

# print("{x} sal is {y} age is {z}".format(x=name, y=sal, z=age))

# A = 1

# print(f"{A} is a good boy")

#
# remove duplicate characters i/p =prashant op= prashnt



# for i in name:
#     if i not in reslt:
#         reslt += i

# duplicate logic
# name = "prashant"
# reslt =""
# N= len(name)
# for i in range(N-1,-1,-1)
# if i not in reslt:
#     reslt +=i
# print(reslt)    

# for i in name:
#     reslt = i +reslt ..// postfix method to reverse a string
# print(reslt)               

 #check pallindrome
# name = "racecab"
# print(name[::-1])
# print(name)

# if name == name[::-1]:
#     print("palindrome")
# else:
#  print("not palindrome")


# vowels = ['a','e','i','o','u']
# name ="hello"
# cons =0 
# vows =0 
# for i in name:
#     if i in vowels:
#        vows += 1
#     else:
#        cons += 1
# print(cons)
# print(vows)       

# anagram inppt "listen "oupt = "silent"
# inp = "listen"
# out = "silent"
# if sorted(inp) ==sorted(out):
#     print("Anagram")
# else: print("not a anagram")

# encode = "'sasgg54@#vscad'"
# count = 0
# for ch in encode:
#     if ch == " ":
#         count +=1
#     elif not (
#         (ch >= 'a' and ch <= 'z') or
#         (ch >= 'A' and ch <= 'Z') or
#         (ch >= '0' and ch <= '9')
#     ):
#         count += 1
# print(count)

# str = "this is a test"
# print(str.title())

# print('prashantjha'.isalnum())
# print('prashantjha'.isalpha())
# print('77777'.isdigit())
# print('prashantJha'.islower())
# print(''.islower())
# print('PRASHANT'.isupper())
# print('myn name is prashant'.islower())
# print(''.istitle())
# print(''.isspace())
# print('hello'.startswith("he"))
# print('hello'.endswith("lo"))


# print("prashant".find("b"))
# print("prashant".index("r"))
# print("prashant".count("a"))

# for i in range(1,4):
#     for j in range(1,4):
#         print(i,end= " ")
#     print()

# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(n,end=" ")
#     print()
    
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,n+2-1):
#         print(chr(64+j),end=" ")
#     print()

import time 
n=int(input("enter the no of rows"))
for i in range(1,n+1):
    print(" "*(n-i),end = "")
    for j in range(1,i+1):
        time.sleep(3)
        print("*",end =" ")
    print()    
