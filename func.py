import django_setup
from datetime import datetime
from django.utils import timezone
from project import models

#Add subject 1
def add_subject(name, teacher):
    if models.Subject.objects.filter(name=name).exists():
        return None
    if not models.Teacher.objects.filter(name=teacher).exists():
        return None
    subject = models.Subject(name=name, teacher=teacher)
    subject.save()
    return subject

#Update subject teacher 2
def update_subject(subject_name, new_teacher):
    try:
        subject = models.Subject.objects.get(name=subject_name)
        subject.teacher = new_teacher
        subject.save()
        return subject
    except models.Subject.DoesNotExist:
        return None

#Delete subject  3  
def delete_subject(subject_name):
    try:
        subject = models.Subject.objects.get(name=subject_name)
        subject.delete()
        return True
    except models.Subject.DoesNotExist:
        return False
    
#Add class 4
def add_Class(name, students_count, teacher):
    if models.Teacher.objects.filter(name = teacher).exists():
        return None
    if models.Class.objects.filter(name=name).exists():
        return None
    school_class = models.Class(name=name, students_count=students_count, teacher=teacher)
    school_class.save()
    return school_class

#Update class count 5
def update_class_count(class_name, new_students_count):
    try:
        school_class = models.Class.objects.get(name=class_name)
        school_class.students_count = new_students_count
        school_class.save()
        return school_class
    except models.Class.DoesNotExist:
        return None

#Update class teacher 6
def update_class_teacher(class_name, new_teacher):
    if not models.Teacher.objects.filter(name=new_teacher).exists():
        return None
    try:
        school_class = models.Class.objects.get(name=class_name)
        school_class.teacher = new_teacher
        school_class.save()
        return school_class
    except models.Class.DoesNotExist:
        return None
    
#delete class 7
def delete_class(class_name):
    try:
        school_class = models.Class.objects.get(name=class_name)
        school_class.delete()
        return True
    except models.Class.DoesNotExist:
        return False
    
#Add teacher 8
def add_teacher(name, subject):
    if models.Subject.objects.filter(name = subject).exists():
        return None
    teacher = models.Teacher(name=name, subject=subject)
    teacher.save()
    return teacher


#Add student 9
def add_student(name, age, student_class):
    if not models.Class.objects.filter(name=student_class).exists():
        return None
    student = models.Student(name=name, age=age, student_class=student_class)
    student.save()
    return student


def add_schedule(class_name, subject_name, teacher_name, time_str):
    class_obj = models.Class.objects.filter(name=class_name).first()
    if not class_obj:
        print(f" Клас '{class_name}' не знайдено")
        return None

    subject_obj = models.Subject.objects.filter(name=subject_name).first()
    if not subject_obj:
        print(f" Предмет '{subject_name}' не знайдено")
        return None

    teacher_obj = models.Teacher.objects.filter(name=teacher_name).first()
    if not teacher_obj:
        print(f" Вчитель '{teacher_name}' не знайдено")
        return None

    try:
        naive_dt = datetime.strptime(time_str, "%Y-%m-%d %H:%M")
        aware_dt = timezone.make_aware(naive_dt)
    except ValueError:
        print(" Невірний формат дати, має бути YYYY-MM-DD HH:MM")
        return None

    schedule = models.Schedule(
        class_name=class_obj,
        subject=subject_obj,
        teacher=teacher_obj,
        time=aware_dt
    )
    schedule.save()
    return schedule




def add_grade(student, subject, grade):
    if not models.Student.objects.filter(name=student).exists():
        return None
    if not models.Subject.objects.filter(name=subject).exists():
        return None
    grade_entry = models.Grade(student=student, subject=subject, grade=grade)
    grade_entry.save()
    return grade_entry

def view_schedule():
    return models.Schedule.objects.all()

def view_student_grades(student_name):
    if not models.Student.objects.filter(name=student_name).exists():
        return None
    return models.Grade.objects.filter(student = student_name).first()

def view_all_subjects():
    return models.Subject.objects.all()

def view_all_students():
    return models.Student.objects.all()

def view_all_teachers():
    return models.Teacher.objects.all()

