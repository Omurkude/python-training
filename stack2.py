# import sys
# # Stack implementatipn without size limit
# class Stack:
#     def __init__(self, size):
#         self.mystack = []      
#         self.stackize = size

#     def isFull(self):
#        if len(self.mystack ) == self.stackize:
#           return True
#        else:
#           False
#     def push(self,value):
#      if self.isFull():
#         print("stack is  full")
#      else:
#         self.mystack.append(value)
#      print("Element push")

#     def display(self):
#      print(self.mystack)

#     def isEmpty(self):
#        if self.mystack == []:
#           return True
#        else:
#           False
   

#     def pop(self):
#        if self.isEmpty():
#           print("stack is empty")
#        else: 
#           print(self.mystack.pop())
#     def peek(self):
#        if self.isEmpty():
#           print("stak is empty")
#        else:
#           print(self.mystack[-1])
#     def deletestack(self):
#        self.mystack = None
# size = int(input("enter the size of stack"))
# obj = Stack(size)
# while True:
    
#     print("stack has created")
#     print("1. push operation")
#     print("2. display text")
#     print("3. pop operation")
#     print("4. peek operation")
#     print("5. delete operation")
#     choice = int(input("enter your choice"))
#     if choice ==1 :
#         value = int(input("Enter value to push in stack:"))
#         obj.push(value)
#     elif choice == 2:
#         obj.display()
#     elif choice == 3:
#         obj.pop()
#     elif choice == 4:
#         obj.peek()
#     elif choice == 5:
#         obj.deletestack()
# #     else :
# #         sys.exit()

# num = int(input("Enter number: "))

# digit = int(input("Enter digit: "))

# count = 0

# while num > 0:

#     rem = num % 10

#     if rem == digit:
#         count += 1

#     num = num // 10

# print(count)
    
# add student show student  update student  deleete sstudent exit
# add student studetn id roll no name  city 
# def func(value,values):
#     var =1 
#     values[0] = 44
#     t=3
#     v =[1,2,3]
#     print(t,v[0]

def f(i,values=[]):
    values.append(i)
    print (values) 
f(1)
f(2)
f(3)

