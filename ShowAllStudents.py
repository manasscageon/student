import Student as student

path = r"C:\Users\Manas Pandey\Documents\students.txt"
student_dict = {}
students_list = []
roll_dict = {}
marks_dict = {}

def print_student():
    with open(path) as file:
        for readline in file:
            line = readline.strip().split()
            if len(line) >= 5:
                marks_dict = {
                    "H": line[2],
                    "E": line[3],
                    "M": line[4]
                }
                s1 = student.Student(line[0], line[1], marks_dict)
                s1.display()

def make_dict():
    student_dict.clear()
    with open(path) as file:
        for readline in file:
            line = readline.strip().split()
            if len(line) >= 5:
                marks_dict = {
                    "H": line[2],
                    "E": line[3],
                    "M": line[4]
                }
                student_dict[line[0]] = {"name": line[1], "marks": marks_dict}
    return student_dict

def make_list():
    students_list.clear()
    with open(path) as file:
        for readline in file:
            line = readline.strip().split(" ")
            students_list.append(line)
    return students_list

def search_student(roll_no):
    students = make_dict()
    for roll_no in students.keys():
        return students[roll_no]


# def sort_by_marks():
#     list = make_list()
#     mark_di = {}
#     for mark in list:





print_student()
make_list()
x = search_student(2)
print(x)

# sort_by_marks()
