class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

students = [Student("Joe", 0.46), Student("Amy", 0.72), Student("Mark", 0.88), Student("Zach", 0.75), Student("Jane", 0.84), Student("Sarah", 0.63)]

student_results = []

for student in students:
    student_results.append(f'{student.name} Pass' if student.score > 0.7 else f'{student.name} Failed')

print(student_results)

map_results = list(map(lambda student: student.name, students))
print(map_results)



















# Challenge
# Use map to mulltiply all these numbers by 2

numbers = [1,2,3,4,5]
