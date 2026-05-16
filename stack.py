import sys
# class Name:
#     age =30
#     def display(self):
#         print("hello world")

# obj = Name()
# print(obj.age)
# obj.display()

# class Studentn:
#     def __init__(self):
#         self.name = "prashant"
#         self.age = 30

#     def display(self):
#         print("Name", self.name)
#         print("age", self.age)
# stobj = Studentn()


# class Message :
#     def __init__(self):
#         print("im a cosntructoe")
#     def shows(self):
#         print("class program") 
# obj1 = Message()   
# # obj1.shows()
# # obj2 = Message()

# class StudentInfo:
#     def __init__(self,name , age , rollNo):
#         self.name = name
#         self.age = age
#         self.rollNo = rollNo

#     def displyastudentinfo(self):
#         print("naem",self.name)
#         print("age",self.age)

# studentobj = StudentInfo("praksh",34,101)
# studentobj.displyastudentinfo()
        

# Stack implementatipn without size limit
class Stack:
    def __init__(self):
        self.mystack = []      
    def push(self,value):
     self.mystack.append(value)
     print("Element push")

    def display(self):
     print(self.mystack)

    def isEmpty(self):
       if self.mystack == []:
          return True
       else:
          False

    def pop(self):
       if self.isEmpty():
          print("stack is empty")
       else: 
          print(self.mystack.pop())
    def peek(self):
       if self.isEmpty():
          print("stak is empty")
       else:
          print(self.mystack[-1])
    def deletestack(self):
       self.mystack = None
obj = Stack()
while True:
    
    print("stack has created")
    print("1. push operation")
    print("2. display text")
    print("3. pop operation")
    print("4. peek operation")
    print("5. delete operation")
    choice = int(input("enter your choice"))
    if choice ==1 :
        value = int(input("Enter value to push in stack:"))
        obj.push(value)
    elif choice == 2:
        obj.display()
    elif choice == 3:
        obj.pop()
    elif choice == 4:
        obj.peek()
    elif choice == 5:
        obj.deletestack()
    else :
        sys.exit()

