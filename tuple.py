#tuple is exactly similar as a list datatype inly diff is list is mutable and but tuple is  immutable
# mytuple =("prashant","ashish ", "rahu;","sandip ", "komal ", "ankush",)
# print(mytuple)
# print(type(mytuple))
# mytuple[3] ="sunil"
# print(mytuple)
# init_tuple =()
# print(init_tuple.__len__()) ## default value is 0

# init_tuple_a = "a","b"

# init_tuple_b = ("a","b")
# print(init_tuple_a == init_tuple_b)#true
# init_tuple_a = '1','2'
# init_tuple_b = ("3","4")


# print(init_tuple_a + init_tuple_b)

# l = [1, 2, 3]

# init_tuple = ('python',) * (len(l) - l[::-1][0])

# print(init_tuple)

# init_tuple = ('python',) *3# without comma string  with comma tuple
# print(type(init_tuple))

# inittuple =((1,2))* 7
# print(inittuple)
# print(len(inittuple[3:8]))

# mydict = {
# 101:"prashant",
# 102:"ashish",
# "103": "mophini",
# "104":"tribia",
# 101: "ashish",
# 104: "ashish"
# }
# # print(mydict)

# # a= mydict[102]
# # print(a)


# # mydict[102] = "peter"
# # print(mydict)


# #only for print key x =0 =1
# # for x in mydict:
# # #     print(x)
# # for x in mydict.values():
# #     print(x)

# # mydict["mobile_no"] = 464643738 # adding new key calue
# print(mydict)

# # mydict.pop(101)
# # print(mydict)

# # a ={(1,2):1,(2,3):2,(4,5):3}
# # print(a[4,5])

# # b ={'a':1,'b':2 ,'c':3} 
# # print(['a','b'])

# box ={}
# jars = {}
# crates = {}
# box['biscuit'] =1
# box['cake'] = 3
# jars['jam'] =4 
# crates['box'] = box
# crates['jars'] = jars 
# print(len(crates[box]))

# dict ={'c':97,'a':96 , 'b':98}
# for _ in sorted(dict):
#     print(dict[_])


# rec = {"name": "python","Age":"20"}
# r =rec.copy()
# print(id(r) ) == id(rec)
# print(id(r))
# print(id(rec))

# d = {
#     "a": 10,
#     "b": 50,
#     "c": 30
# }

#  = 0

# for i in d:
#     if d[i] > max_value:
#         max_value = d[i]

# # print(max_value)
# arr = [1, 2, 1, 3, 2]

# freq = {}

# for i in arr:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1

# print(freq)


# num =123
# a =num%10
# num = num//10
# b =num%10
# c =num//10
# rev = a*100+b*10+c*10
# print(rev)

# amount = int(input("Enter amount: "))

# print("100 notes =", amount // 100)

# print("50 notes =", (amount % 100) // 50) # 30 le divide krn
# print("20 notes =", ((amount % 100) % 50) // 20)
# print("10 notes =", (((amount % 100) % 50) % 20) // 10)
# print("5 notes =", ((((amount % 100) % 50) % 20) % 10) // 5)
# print("2 coins =", (((((amount % 100) % 50) % 20) % 10) % 5) // 2)
# print("1 coins =", ((((((amount % 100) % 50) % 20) % 10) % 5) % 2) // 1)


# #maximum conecutive ones
# arr = [1,1,0,1,1,1]

# count = 0
# maximum = 0

# for i in arr:

#     if i == 1:
#         count += 1

#         if count > maximum:
#             maximum = count

#     else:
#         count = 0

# print(maximum)



i =1 
while i<=5:
    print(i)
    i+=1

    # function modularity particular task particualr module self conatin block runs multiple time as much as we cwajt