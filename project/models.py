from django.db import models

class Subject(models.Model):
    name  = models.CharField(max_length=100)
    teacher = models.CharField(max_length=100)

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='teachers') 


class Class(models.Model):
    name = models.CharField(max_length=100)
    students_count = models.IntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    student_class = models.ForeignKey(Class, on_delete=models.CASCADE)



class Schedule(models.Model):
    class_name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    time = models.DateTimeField()


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.CharField(max_length=2)
    