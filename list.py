# mylist = ["prashnat" , "komal","ankush","ashish",77,"sandip",60.52 , "prashnat"]
# print (mylist)
# print (type(mylist))
# print (mylist[0])
# print (mylist[1])
# print (mylist[2])
# print (mylist[-1])
# print (mylist[2:5])
# print (mylist[:5])
# print (mylist[1:])
# print (mylist[1:8:2])

# if "ankush" in mylist:
#     print("yes ankush is available")
# else:print("not available")    


# mylist.append('harsh') # append value onn top  and right side end 
# mylist.append("laxman")
# print(mylist)

# append extend  both work like same 
# to add an item at specific position


# what if i want to append value at given index
# mylist.insert(3,"sanket")
# print(mylist)

# to remove 
# mylist.remove("sandip")
# print(mylist)

# to copy 
#

# mylist = [["prashant" , 'jha'],['85 ,56'] , [440022,"yyy"]]
# print("example og multidimensional list :")
# print(mylist)
# # print(mylist[row][col])
# print(mylist[0][0])
# print(mylist[0][1])
# print(mylist[1][0])
# print(mylist[2][0])
# print(mylist[2][1])

# how to del list
# list2 = [50,25,50,'prashant']
# del list2
# # del list
# print(list2)
# list2 = [50,25,50,'prashant']
# list2.clear()
# print(list2)

# name ="prashant"
# print(name)
# myname=list(name)
# print(myname)

#

# mylist = [0, 1, 4, 0, 2, 5]

# result = []

# for i in mylist:
#     if i == 0:
#         mylist.remove(i)
#         mylist.append(i)



# print(mylist)

# list =[7 ,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])

# a= [1,2,3,4,5,6,7,8,9]
# a[::2]= 10,20,30,40,50,60
# print(a) value error check these once 

a =[1,2,3,4,5]
print(a[3:0:-11])
arr=[[1,2,3,4],
     [4,5,6,7],
     [8,9,10,11],
     [12 ,13 ,14,15],
     ]
for i in range(0,4):
    print(arr[i])

    arr=[1,2,3,4,5,6]
    for i in range(1,6):
        arr[i-1] = arr[i]

for i in range(0,6):
    print(arr[i],end='')


#list lic

arr1 = [1,2,3]
arr2 = [2,3,4]
arr3 = [3,4,5]    

result =[]
for i in arr1:
    for i in arr2 and i in arr3:
     result.append(i)
print(result)



mylist = []
N =int(input("enter the value of N"))
for i in range(N):
   val =int(input("enter the vvalue"))
   mylist.append(val)
   print (mylist)