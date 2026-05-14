# def hello():
#     print("hello world")
# hello()# calling function 
# hello()# calling function 


def arithmetic(a,b):
    # a = int(input("enter value of a "))
    # b = int(input("enter value of B"))
    add = a+b
    sub = a-b
    mul = a/b
    div = a*b
    return  add , sub, mul ,div
# print(arithmetic())

# result = arithmetic()
# print("arithmetic", result)
    # return satement tuple me deta hai
    # possible to return value

# how many common types of arguments passed in function
# ans =positional ,keyword , default ,variabble length/variable number of arguments
# positional argument
result =arithmetic(5,5)



# keyword argument
def credential(username ,password):
    if username == password:
        print("logged in")
    else:
        print("invalid crdentials")
    
credential(username = "admin" ,password="admin")

# default argument
# def cityName(city ="pune"):
#     print(city)

# cityName("nagpur")
# cityName("bombay")
# cityName()

def cityname(*Name):
    print(Name)
cityname("nagpur" ,"delhi")    

# modularity approach

def add():
    a = int(input("Enter value of a: "))
    b = int(input("Enter value of b: "))
    print("Addition =", a + b)

def sub():
    a = int(input("Enter value of a: "))
    b = int(input("Enter value of b: "))
    print("Subtraction =", a - b)

def mul():
    a = int(input("Enter value of a: "))
    b = int(input("Enter value of b: "))
    print("Multiplication =", a * b)


while True:

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add()

    elif choice == 2:
        sub()

    elif choice == 3:
        mul()

    elif choice == 4:
        print("Program exited")
        break

    else:
        print("Invalid choice")


def findBiggestNUmber(sampleArray):
    biggestNumberr =sampleArray[0]
    for index in range(1,len(sampleArray)):
        if sampleArray[index]  > biggestNumberr:
            biggestNumberr = sampleArray[index]
    print(biggestNumberr)        

sampleArray =[5,6,7,9,7,2,3,4]
findBiggestNUmber(sampleArray)