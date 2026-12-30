class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def display(self):
        print("Name:", self.name)
        print("Average:", self.average())


s1 = Student("Ram", [80, 85, 90])
s2 = Student("Sita", [90, 95, 88])

s1.display()
s2.display()