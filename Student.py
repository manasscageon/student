class Student:
    def __init__(self, roll_no, name,  Marks):
        self.name = name
        self.roll_no = roll_no
        self.Marks = Marks
    def average(self):
        average = 0
        for x in (self.Marks.values()):
            average += int(x)
        average = average /3 #len(self.Marks)
        return average
    def display(self):
        print(f"Roll no.- {self.roll_no}, Name- {self.name}, Average- {self.average():.2f} ")