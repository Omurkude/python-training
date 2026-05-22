import re 
count  = 0 
# pattern = re.compile("function")
# matcher = pattern.finditer(" a  python function is defined bya def  statement othon gennaral store python syntax looks like this : function name(paameter list :)")
# for i in matcher:
#     count +=1
#     print(i.start() , " " ,i.end() , " " , i.group())
# print ("the number of occurrence", count )


# matcher =re.finditer("Hi","Hihihih")
# for i in matcher:
#  count+=1
#  print(i.start() , " " ,i.end() , " " , i.group())
#  print("the number of occurrences",count)

# obj = input("enter any char")
# objmatch = re.finditer(obj,"a7b@k9z")
# for i in objmatch:
#     print(i.start() , " " ,i.end() , " " , i.group())

# a = input("enter string to perform match operation")
# match = re.fullmatch(a,"pythonisvery")
# print(match)
# if match != None:
#     print("match found")
# else:
#     print("matchnot foundn")

s =input("Enter mail id  :")
m =re.fullmatch("[0-5]\d{9}",s)
if m!= None:
    print("Valid ")
else:
    print('Invalid ')

