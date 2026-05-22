# # linked list implemntation cuz performane and spedd 

# class Node:
#     def __init__(self,value = None):
#         self.value = value 
#         self.next = None
# class Linkedlist:
#     def __init__(self):
#         self.head = None

# class Stack :
#     def __init__(self):
#         self.Linkedlist  = Linkedlist()

#     def __iter__(self):
#        curNode = self.head
#        while curNode:
#            yield curNode
#            curNode = curNode.next
#     def IsEmpty(self):

#         if self.Linkedlist.head == None:
#             return True
#         else:
#             return False
        
#     def pop(self):
#         if self.IsEmpty():
#             return "There is no any Element in the stack"
#         else:
#             nodevalue = self.Linkedlist.head.value
#             self.Linkedlist.head = self.Linkedlist.head.next 
#             return nodevalue
        
#     def peek(self):
#         if self.IsEmpty():
#             return "there are no element in the stcak"
#         else:
#             nodevalue = self.Linkedlist.head.value
#             return nodevalue
#     def push(self,value):
#         node = Node(value)
#         node.next = self.Linkedlist.head 
#         self.Linkedlist.head = node

# customStack = Stack()
# customStack.push(1)
# customStack.push(2)
# customStack.push(3)
# customStack.push(5)
# print(customStack)


class Node:
    def __init__(self,value = None):
     self.value = value 
     self.next = None

    def __str__(self):
       return str(self.value)
    
class Linkedlist:
   def __init__(self):
       self.head = None
       self.tail = None

   def __iter__(self):
       curNode = self.head
       while curNode:
          yield curNode
          curNode  = curNode.next

class Queue :
   def __init__(self):
      self.Linkedlist = Linkedlist()  

   def __str__(self):
          values = [str(x)for x in  self.Linkedlist]
          return ' '.join (values)
   def Isempty(self):
      pass
   def  peek(self):
       if self.Isempty():
           return "therer is non elemrnt"
       else:
           return self.linkedList.head