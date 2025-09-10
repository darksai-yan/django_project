from project import models
def create_initial_data():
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



    first_lesson = models.Schedule(class_name="10A", subject=math, teacher=mr_smith, time="2024-09-01 09:00")
    first_lesson.save()
    second_lesson = models.Schedule(class_name="10B", subject=physics, teacher=dr_brown, time="2024-09-01 10:00")
    second_lesson.save()


    Alice_grade1 = models.Grade(student=student_1, subject=math, grade="A")
    Alice_grade1.save()

    Alice_grade2 = models.Grade(student=student_1, subject=physics, grade="B")
    Alice_grade2.save()


    Bob_grade1 = models.Grade(student=student_2, subject=math, grade="C")
    Bob_grade1.save()

    Bob_grade2 = models.Grade(student=student_2, subject=physics, grade="A")
    Bob_grade2.save()