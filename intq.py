
import logging
# try :
#      a = int(input("Enter element"))
#      b = int(input("Enter element"))
#      print(a/b)
# # except (ZeroDivisionError ,ValueError)as msg :
# #      print(msg) can do multiple
# except ZeroDivisionError :
#      print("cannot divided by zerooo")
# except ValueError:
#      print("Enter only numbers")
# except:
#      print("abc")
# else: 
#      print("Everything is OK")
# finally:
#      print("program executed")
     # wrong input and logical causes  # we can t ake multiple exception insingle blocks


# loggingimport logging

logging.basicConfig(filename="newfile.txt", level=logging.DEBUG)

try:
    a = int(input("enter first integer no"))
    b = int(input("enter second integer no"))
    print(a / b)

except (ZeroDivisionError, ValueError) as message:
    print(message)
    logging.exception(message)

print("Logging Level is set up. Check 'newfile.txt' for log details.")