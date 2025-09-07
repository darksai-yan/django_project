from project import models

math = models.Subject(name="Mathematics", teacher="Mr. Smith")
math.save()
physics = models.Subject(name="Physics", teacher="Dr. Brown")
physics.save()

mr_smith = models.Teacher(name="Mr. Smith", subject=math)
mr_smith.save()
dr_brown = models.Teacher(name="Dr. Brown", subject=physics)
dr_brown.save()

class_10A = models.Class(name="10A", students_count=30, teacher=mr_smith)
class_10A.save()
class_10B = models.Class(name="10B", students_count=25, teacher=dr_brown)
class_10B.save()

student_1 = models.Student(name="Alice", age=15, student_class=class_10A)
student_1.save()
student_2 = models.Student(name="Bob", age=16, student_class=class_10B)
student_2.save()
