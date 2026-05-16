# # def hello():
# #     print("hello world")
# # hello()# calling function 
# # hello()# calling function 


# def arithmetic(a,b):
#     # a = int(input("enter value of a "))
#     # b = int(input("enter value of B"))
#     add = a+b
#     sub = a-b
#     mul = a/b
#     div = a*b
#     return  add , sub, mul ,div
# # print(arithmetic())

# # result = arithmetic()
# # print("arithmetic", result)
#     # return satement tuple me deta hai
#     # possible to return value

# # how many common types of arguments passed in function
# # ans =positional ,keyword , default ,variabble length/variable number of arguments
# # positional argument
# result =arithmetic(5,5)



# # keyword argument
# def credential(username ,password):
#     if username == password:
#         print("logged in")
#     else:
#         print("invalid crdentials")
    
# credential(username = "admin" ,password="admin")

# # default argument
# # def cityName(city ="pune"):
# #     print(city)

# # cityName("nagpur")
# # cityName("bombay")
# # cityName()

# def cityname(*Name):
#     print(Name)
# cityname("nagpur" ,"delhi")    

# # modularity approach

# def add():
#     a = int(input("Enter value of a: "))
#     b = int(input("Enter value of b: "))
#     print("Addition =", a + b)

# def sub():
#     a = int(input("Enter value of a: "))
#     b = int(input("Enter value of b: "))
#     print("Subtraction =", a - b)

# def mul():
#     a = int(input("Enter value of a: "))
#     b = int(input("Enter value of b: "))
#     print("Multiplication =", a * b)


# while True:

#     print("\n1. Addition")
#     print("2. Subtraction")
#     print("3. Multiplication")
#     print("4. Exit")

#     choice = int(input("Enter your choice: "))

# #     if choice == 1:
# #         add()

# #     elif choice == 2:
# #         sub()

# #     elif choice == 3:
# #         mul()

# #     elif choice == 4:
# #         print("Program exited")
# #         break

# #     else:
# #         print("Invalid choice")


# # def findBiggestNUmber(sampleArray):
# #     biggestNumberr =sampleArray[0]
# #     for index in range(1,len(sampleArray)):
# #         if sampleArray[index]  > biggestNumberr:
# #             biggestNumberr = sampleArray[index]
# #     print(biggestNumberr)        

# # sampleArray =[5,6,7,9,7,2,3,4]
# # findBiggestNUmber(sampleArray)


# # def linearsearch(array ,target):
# #     for i in range(0,len(array)):
# #         if array[i]== target:
# #             return i 
      
# #     return -1 
        
# # array =[1,2,3,4,5,6,7,4,9]
# # target = 7
# # result = linearsearch(array,target)
# # if result == -1:
# #     print("target value  not found")
# # else:
# #     print("elememt found at index  "+ result)


# # city = input("Enter your city Name:")
# # scity = city.strip()
# # if scity =='Hyderabad':
# #     print ("hello Hyderabad..adab")

# # elif scity =='Chennai':
# #     print("hello Madrasi..Vanakkam")
# # elif scity =='Bnaglore':
# #     print("hello kannadiga .. shubhodya")
# # else: 
# #     print("your entered city is invalid")


# # arr = [[100,198,333,323],
# #        [122,232,221,111],
# #        [223,565,245,764]]
# # newlist = []
# # for i in range(0,3):
# #     j= 0
# # max = mylist    for j in range(4):

# s = "prashant * is  *a* good* programmer"
# count = 0
# result =""
# for ch  in s:
#     if ch == "*":
#         count +=1
#     else:
#         result += ch
# output = "*"*count+result
# print(output)     

# so we have to calculate the hra of basic salry = 20%
#ta 30 da 45
# basic_salary = 20000
# hra = basic_salary * 20 / 100
# ta = basic_salary * 30 / 100
# da = basic_salary * 45 / 100
# gross_salary = basic_salary + hra + ta + da
# print("HRA =", hra)
# print("TA =", ta)
# print("DA =", da)
# print("Gross Salary =", gross_salary)


# # binary serach code
# def binarySearch(array ,target):
#     low = 0 
#     high = len(array)-1
#     while low <=high:
#         mid = low + (high - low) // 2
#         if array[mid] == target:
#             return mid 
#         elif array[mid] < target:
#             low = mid + 1
#         else: high = mid-1
#     return -1

# # array = [2,4,5,9,11,13,14,15,19,20,22,23,27,30,32,39,42,44,45,49,51,53,54,55,59,60,62,63,67,70,72,79]
# # target = 72 
# # result  = binarySearch(array,target)
# # if result == -1:
# #     print("element not found")
# # else:
# #     print("Element Found")


# # bubble sort 
# def bubblesort(array):
#     for i in  range (len(array)-1):
#         for j in range(len(array)-i-1): # -i-1 cuz whyt o iterate men that much
#             if array[j] > array[j+1]:
#                 temp = array[j]
#                 array[j] = array[j+1]
#                 array[j+1] = temp 
#             print (array)
#         print()




# array = [64,34,25,12,22,11,90]
# bubblesort(array)

def wiproans(array2):

   
    for i in range(len(array2)):

        for j in range(len(array2) - i - 1):

            if array2[j] > array2[j + 1]:

                temp = array2[j]
                array2[j] = array2[j + 1]
                array2[j + 1] = temp


    count = 0

    
    for i in range(len(array2) - 1):

        if array2[i] == array2[i + 1]:

            if i == 0 or array2[i] != array2[i - 1]:
                count += 1


    if count == 0:
        return -1

    else:
        return count


array2 = [1,2,2,3,3,4]

print(wiproans(array2))
        



array2 =[5,7,8,3,7,8,9,2,3]







