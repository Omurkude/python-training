# # # why python is  dynamic  : cuz type mention nhi krna pdtaa
# # age =33
# # pi =3.14
# # name = "om"
# # result = True 
# # print(type(name))
# # print(type(pi))
# # print(type(age))
# # print(type(result))

# # print(id(age))

# # # why all fundamental datatypes are immutable
# # math = 50
# # chem = 50 
# # print(id(chem))


# # # simple if 
# # print(2+2)
# # print("2"+"2")

# # a= int (input("Enter first Number : ")) #2
# # # b= input("Enter second Number : ") # "2"
# # # print(a+b)

# # print(int(3.14))
# # print(int(True)) # =-1 
# # print(int(False)) # = 0
# # #print(float(4,22))
# # print(float('4'))
# # # we cannot convert complex value to int 
# # #we can not convet floating point value to string to int
# # # we cant convert string name  to int '''

# # print(complex(3))
# # print(complex(12,5))
# # print(complex(True))
# # print(complex(False))
# # print(complex("5"))
# # print(complex("5,6"))
# # print(complex("name"))
# # print(complex(5 , -3))
# # print(complex(True,False))
# # bool i used to convert
# print(bool(0)) #flasee is 0
# print(bool(15))
# print(bool(3.14))
# #print(bool(0,0))
# print(bool(1+2))
# print(bool(0+0))
# print(bool(-1))
# print(bool(False))
# print(bool(True))



# # simple if 
# a= int(input("enter a  single digit"))
# if a >0:
#     print("positive number")


# if a<0:
#     print("negative")   


# # if a ==0:
# #     print("zero")


# # if else 

# day = input("Enter day: ").upper()

# if day == "SATURDAY" or day == "SUNDAY":
#     print("Weekend")
# else:
#     print("weekday keep working")    

    
# per = 65
# if per >=65:
#     print("grade A")
    
# elif per <=65 and per >=50 :
#     print("grade b")

# else: 
#     print("Fail")     

# ord function is used to convert values to asccii values

# chr = ord(input("enter a word "))
# if chr>=65 and chr<=90:
#     print("upper")
# elif chr >=97 and chr <=122:
#     print('lower case')
     
# elif chr >=48 and chr <=57:
#     print('digit')
# else:
#     print("special symbol")    


#membership operator  in otin
# name = "help4code"
# print("z" in name)    
# #identity operator ( add comprarison) is isnot
# math = 50
# chem = 50
# print(math is chem)


# for initializationcondition  inc /dec
# for i in range(2,10,2):# 2 4 6 8
#     print(i)

# for i in range(5 ,0,-1):
#     print(i)   
    
# for i  in range(1 ,11 ):
#     print(i*2) 

# 
# for i in range(1,11):
#     print(i*2 ,i*3 ,i*4 ,i*5)
# print()
# for i in range(1,11):
#     print(i*11  , i*12 , i*13)


# # wap to accept three papers amrks and callculate total percentage and chek if he/she is passed in all the subject so print pass else print fall    
# #if percentage is greater than 65 and gender = "mal"  so he is eligible  for pplacement sle not eligible


# m1 = int(input("Enter marks for paper 1: "))
# m2 = int(input("Enter marks for paper 2: "))
# m3 = int(input("Enter marks for paper 3: "))

# total = m1 + m2 + m3
# percentage = total / 3

# gender = input("Enter gender: ").lower()

# print("Total =", total)
# print("Percentage =", percentage)

# if m1 >= 35 and m2 >= 35 and m3 >= 35:
#     print("PASS")
    
#     if percentage > 65 and gender == "male":
#         print("Eligible for placement")
#     else:
#         print("Not eligible for placement")

# else:
#     print("FAIL")

# for i in range (1,5):
#     if i ==3:
#          break
    
    # ouput 1245 5421
# zip function  we can take multiple range function insifde zip()
# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i ==3 and j==3:
#         continue
#     print(i, " ",j) i values is by default 1
 



      