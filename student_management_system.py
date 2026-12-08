class Student:

    def __init__(self, name, age, department, score):
        self.name = name
        self.age = age
        self.department = department
        self.score = score

    def get_grade(self):
        if self.score >= 70:
            return "A"
        elif self.score >= 60:
            return "B"
        elif self.score >= 50:
            return "C"
        elif self.score >= 45:
            return "D"
        elif self.score >= 40:
            return "E"
        else:
            return "F"

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Score:", self.score)
        print("Grade:", self.get_grade())


students = [
    Student("John", 20, "Computer Science", 85),
    Student("Mary", 21, "Mathematics", 92),
    Student("David", 19, "Physics", 68)
]

for student in students:
    student.display_info()
    print()
