#ENQUEUE ,dequeue 
import sys 
class Queue:
    def __init__(self, size):
        self.myQueue = []
        self.QUeueSize = size

    def isFull(self):
        if len(self.myQueue) == size:
            return True 
        else:
            return False
        
    def enQueue(self,value):
        if self.isFull():
            print("queue is full")
        else:
            self.myQueue.append (value)
    def display(self):
        print(self.myQueue)

    def isEmpty(self):
        if self.myQueue ==[]:
            return True
        else :
            return False
    def deQueue(self):
        if self.isEmpty():
            print("Queue is empty")
        else:
            self.myQueue.pop(0)
    def peek(self):
        if self.isEmpty():
            print("Queue is empty")
        else:
            print(self.myQueue[0])
    def deleteQueue(self):
        self.myQueue =None

size  = int (input("Enter the size of Queue"))
obj = Queue(size)
print("queue has been created :")

while True:
    print("1.Enqueue operation")
    print("2.dequeue operation")
    print("3.display operation")
    print("4.peek operation")
    print("5.Delete Queue")
    print("6.Exit")

    choice = int(input("Enter your choice "))

    if choice == 1:
        value = int(input(" Enter elemnet to add in queue"))
        obj.enQueue()
    elif choice == 2:
        obj.deQueue()
    elif choice == 3:
        obj.display()
    elif choice == 4:
        obj.peek()
    elif choice == 5:
        obj.deleteQueue()
    elif choice == 6:
        sys.exit()

        ### stack using  list  easy to implement speed problem when it goes  stack using linkedlist fast perdormnce implementatio is not easy
        
        
