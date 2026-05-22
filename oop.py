# # class Student:
# #  @staticmethod 
# #  def getpersonaldeatil(firstname ,lastname):
# #      print("your personal detais = " ,firstname,lastname)

# #      @staticmethod
# #      def contact_method(monileNo , rollno):
# #         print("your contact details = "  ,monileNo ,rollno)

# # Student.getpersonaldeatil("prashant" , "jha")
# # Student.getpersonaldeatil(54536465444 , 1001)

# # destructor deallocation krte 

# class college:
#    def collegename(self):
#       print("modern college")

# class stud(college):
#    def Student_info(self):
#       print("prashant jha")
#       print("mechanical")
# class Exam(stud):
#    def subject(self):
#       print("subj1 engineering1")
#       print("subj1 engineering2")
#       print("subj1 engineering3")

# obj = Exam()
# obj.collegename()
# obj.Student_info()
# obj.subject()



class SubMarks:   # class-1
    math = int(input("Enter paper marks of math :"))
    DE = int(input("Enter paper marks of design engineering :"))
    c = int(input("Enter paper marks of c language :"))
    english = int(input("Enter paper marks of english :"))

class PractMarks:   # class-2
    cpract = int(input("Enter practicals marks of c language :"))

class Result(SubMarks, PractMarks):

    def total(self):

        if self.math >= 40 and self.DE >= 40 and self.c >= 40 and self.english >= 40 and self.cpract >= 20:
            print("pass")

        else:
            print("fail")


obj = Result()
obj.total()

# python only supports operattor overaloading

class Rbi:
    def home_loan(self):
        print("homeloadn")

    