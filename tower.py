# Tower of Hanoi
import time

class Tower:

    def __init__(self):
        print("Welcome to Tower Of Hanoi Game\n")

        print("Given Problem")
        print("A = [3,2,1]")
        print("B = []")
        print("C = []\n")

        print("Expected Output")
        print("A = []")
        print("B = []")
        print("C = [3,2,1]\n")

        self.A = [3,2,1]
        self.B = []
        self.C = []

    def display(self):
        print("A =", self.A)
        print("B =", self.B)
        print("C =", self.C)
        print()


    # Pass 1
    def pass1(self):
        temp = self.A.pop()
        self.C.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 1 Completed\n")


    # Pass 2
    def pass2(self):
        temp = self.A.pop()
        self.B.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 2 Completed\n")


    # Pass 3
    def pass3(self):
        temp = self.C.pop()
        self.B.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 3 Completed\n")


    # Pass 4
    def pass4(self):
        temp = self.A.pop()
        self.C.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 4 Completed\n")


    # Pass 5
    def pass5(self):
        temp = self.B.pop()
        self.A.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 5 Completed\n")


    # Pass 6
    def pass6(self):
        temp = self.B.pop()
        self.C.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 6 Completed\n")


    # Pass 7
    def pass7(self):
        temp = self.A.pop()
        self.C.append(temp)

        time.sleep(2)

        self.display()
        print("Pass 7 Completed\n")


obj = Tower()

obj.display()

obj.pass1()
obj.pass2()
obj.pass3()
obj.pass4()
obj.pass5()
obj.pass6()
obj.pass7()