# class Node:
#     def __init__(self,data):
#         self.data = data # instance separate memory
#         self.Next = None
# class Linkedlist:
#     def __init__(self):
#         self.head = None

# linkedlist = Linkedlist()
# linkedlist.head = Node(5)
# second =  Node(10)
# third =  Node(20)
# fourth =  Node(30)

# linkedlist.head.next = second
# second.next = third
# third.next  = fourth


# while linkedlist.head != None:
    
#     print(linkedlist.head.data,"|", linkedlist.head.next,"->0", end = " ")
#     linkedlist.head = linkedlist.head.next

class Node:

    def __init__(self, data):

        self.data = data
        self.next = None


class Linkedlist:

    def __init__(self):

        self.head = None
        self.tail = None


    def addNode(self, value):

        node = Node(value)

        if self.head is None:

            self.head = node
            self.tail = node

        else:

            self.tail.next = node
            self.tail = node


    def display(self):

        temp = self.head

        while temp != None:

            print(temp.data, "->", end=" ")

            temp = temp.next

        print("None")
    def addNodeatBegining(self,value):
        self.node = Node(value)
        if self.head is None:
         self.head = self.node
         self.tail = self.node
        else: 
            self.node.next = self.head
            self.head = self.node
    def addnodeinbetween(self, index, value):

     node = Node(value)

    # insert at beginning
     if index == 0:
        node.next = self.head
        self.head = node

        if self.tail is None:
            self.tail = node

        return

     temp = self.head
     count = 0

    # move till node before required index
     while temp is not None and count < index - 1:
        temp = temp.next
        count += 1

    # invalid index
     if temp is None:
        print("Invalid index")
        return

    # insert node
     node.next = temp.next
     temp.next = node

    # if inserted at last update tail
     if node.next is None:
        self.tail = node
     




if __name__ == '__main__':

    object = Linkedlist()

    while True:

        print("1. Add Node Linkedlist : ")
        print("2. Add Node to begining : ")
        print("3. Add Node in between: ")
        print("4. Add Node at end : ")
        print("5. display the linkedlist : ")
        print("6. Exit: ")

        ch = input("enter your choice ")

        if ch == "1":

            value = int(input("Enter value for node : "))

            object.addNode(value)

            print("Node added")


        elif ch == "2":
            value = int(input("ENTER value"))
            object.addNodeatBegining(value)

            print("Add Node to beginning functionality")


        elif ch == "3":
            value = int (input("ENter the value"))
            index = int (input("ENter the value"))
            object.addnodeinbetween(index,value)
            print("Added Node in between ")


        elif ch == "4":

            print("Add Node at end functionality")


        elif ch == "5":

            object.display()


        elif ch == "6":

            print("Program ended")

            break


        else:

            print("Invalid choice")
    

# when main problem can be divideed into similar sub problem use recursion
# in tree we have to do depth first search in  recurrsion usess stcka memory 