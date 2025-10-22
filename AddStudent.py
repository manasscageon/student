import os
import Student
import ShowAllStudents

def already_added(roll_no):
    for stu in students_list:
        if roll_no == int(stu[0]):
            print("Already Added")
            return True
    return False
def in_valid_marks(mark):
    if mark > 100:
        print("Please enter a number between 1 and 100")
        return True
    if mark < 1:
        print("Please enter a number between 1 and 100")
        return True
    return False
students_list = ShowAllStudents.make_list()

roll_no = int(input("Enter Roll No: "))
if already_added(roll_no):
    exit()

name = str(input("Enter Name: ")).strip()
H= int(input("Enter Marks in Hindi: "))
if in_valid_marks(H):
    exit()
E = int(input("Enter Marks in English: "))
if in_valid_marks(E):
    exit()
M = int(input("Enter Marks in Maths: "))
if in_valid_marks(M):
    exit()
marks_dict = {}
marks_dict[H] = H
marks_dict[E] = E
marks_dict[M] = M
path = r"C:\Users\Manas Pandey\Documents\students.txt"
with open(path, "a") as file:
    save = str(str(roll_no)+" "+ str(name)+" "+ str(H)+" "+ str(E)+" "+str(M)+ "\n")
    file.write(save)
# print(ShowAllStudents.search_student(roll_no))