# #ENQUEUE ,dequeue 
# import sys 
# class Queue:
#     def __init__(self, size):
#         self.myQueue = []
#         self.QUeueSize = size

#     def isFull(self):
#         if len(self.myQueue) == size:
#             return True 
#         else:
#             return False
        
#     def enQueue(self,value):
#         if self.isFull():
#             print("queue is full")
#         else:
#             self.myQueue.append (value)
#     def display(self):
#         print(self.myQueue)

#     def isEmpty(self):
#         if self.myQueue ==[]:
#             return True
#         else :
#             return False
#     def deQueue(self):
#         if self.isEmpty():
#             print("Queue is empty")
#         else:
#             self.myQueue.pop(0)
#     def peek(self):
#         if self.isEmpty():
#             print("Queue is empty")
#         else:
#             print(self.myQueue[0])
#     def deleteQueue(self):
#         self.myQueue =None

# size  = int (input("Enter the size of Queue"))
# obj = Queue(size)
# print("queue has been created :")

# while True:
#     print("1.Enqueue operation")
#     print("2.dequeue operation")
#     print("3.display operation")
#     print("4.peek operation")
#     print("5.Delete Queue")
#     print("6.Exit")

#     choice = int(input("Enter your choice "))

#     if choice == 1:
#         value = int(input(" Enter elemnet to add in queue"))
#         obj.enQueue()
#     elif choice == 2:
#         obj.deQueue()
#     elif choice == 3:
#         obj.display()
#     elif choice == 4:
#         obj.peek()
#     elif choice == 5:
#         obj.deleteQueue()
#     elif choice == 6:
#         sys.exit()

        ### stack using  list  easy to implement speed problem when it goes  stack using linkedlist fast perdormnce implementatio is not easy

        
# fruit ={}
# def addone(index):
#     if index in fruit:
#         fruit[index] +=1
#     else:
#         fruit[index] =1
# addone('Apple')
# addone('banana')
# addone('apple')
# # print(len(fruit))
# d = {}
# n = int(input("enter no of students" ))
# for i in range(n):
#  name = input("enter your name")
#  marks = int(input("enter your marks"))
#  d[name]= marks
# while True:
#  name = input("enter name of studetn to get marks")
#  marks =d.get(name ,-1)
#  if marks ==1 :
#   print("Student not Found")
#  else:
#   print("the marks of name ",name, "are ", marks)
#   option =input(' do you wan to find another student marks yes/ no')
#   if option == "No":
#    break
# print(" thanks for using application")


# # write a program to read ecach charcter o fstring using shile loop in both direction
# # ip learning python is very easy
# # write a program to read each character of string using while loop in both directions

# s = "learning python is very easy"

# # left to right
# i = 0
# print("Left to Right:")

# while i < len(s):
#     print(s[i])
#     i = i + 1


# # right to left
# i = len(s) - 1
# print("Right to Left:")

# while i >= 0:
#     print(s[i])
#     i = i - 1

# v = ['a','e','i','o','u']
# w = input("Enter the word where we will searcch vowels :")
# #
# found = []
# for i in w:
#    if i in v:
#     if i not in found:
#       found.append(i)
# print("found vowels = ",found)
# print('Unique vowels = ',len(found),'from the given word =',w)
  
# n employee 0 to n-1 dist

# x,y,z = map(int,input().split())
# mylist = [] # 29 38 12 48 39 45
# for i in range (x):
#    a = int(input("enter element"))
#    mylist.append(a)
#    for j in mylist :
#     if j>=y and j<=z:
#       print(j,end = '')

# import datetime

# date = datetime.datetime.now()

# print("its now {:%d/%m/%y %H:%M:%S}".format(date))

# x = ['A','B','C']
# y = ['A','B','C']
# z= [1,2,3,4]
# print(x==y) # if dtatemnet nhi rhla t adda chek hotr
# print(x==z)
# print(x !=2)
# # list compression
# s =[i*1 for i in range(1,11)]
# print(s)

# squares ={x:x*x for x in range(1,6)}
# print(squares)
# doubles  = {x:2*x for x in range(1,6)}
# print(doubles)

# a,b = [int(x) for x in input("Enter two nubers").split()]
# print("product is " , a*b )
a,b,c = [float(x) for x in input("Enter 3 nubers").split(',')]
print("the sum is " , a+b+c )




username = "admin"
password= "admin" 
while True:
    u = input("enter your username")
    p = input("enter your password")

    if u == username and p== password:
        print("Login succesfull")
        break
    else:
        print( "repeat")