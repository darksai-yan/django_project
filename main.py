import django_setup

from project import models
from func import *
import datas

data_create = 0
if data_create == 1:
    datas.create_initial_data()
    data_create = 0
n = 1
def main(): 
    global n
    while True:
        print("Вас вітає шкільна система управління!")
        if n == 1:
            print("Оберіть дію:")
            print("1. Додати предмет")
            print("2. Оновити вчителя предмету")
            print("3. Видалити предмет")
            print("4. Додати клас")
            print("5. Оновити кількість учнів у класі")
            print("6. Оновити вчителя класу")
            print("7. Видалити клас")
            print("8. Додати вчителя")
            print("9. Додати студента")
            print("10. Додати урок у розклад")
            print("11. Додати оцінку студенту")
            print("12. Подивитися всі уроки в розкладі")
            print("13. Подивитися всі оцінки студента")
            print("14. Подивитися всі предмети")
            print("15. Подивитися всіх студентів")
            print("16. Подивитися всіх вчителів")
            print("0. Вийти")
            n = 0
        choice = input("Введіть номер дії (0-16): ")

        if choice == '1':
            name = input("Введіть назву предмету: ")
            teacher = input("Введіть ім'я вчителя: ")
            subject = add_subject(name, teacher)
            if subject:
                print(f"Предмет '{name}' додано з вчителем '{teacher}'.")
            else:
                print(f"Предмет з назвою '{name}' вже існує або такого вчителя не існує.")

        elif choice == '2':
            subject_name = input("Введіть назву предмету для оновлення: ")
            new_teacher = input("Введіть нове ім'я вчителя: ")
            subject = update_subject(subject_name, new_teacher)
            if subject:
                print(f"Вчитель предмету '{subject_name}' оновлено на '{new_teacher}'.")
            else:
                print(f"Предмет з назвою '{subject_name}' не знайдено.")
            

        elif choice == '3':
            subject_name = input("Введіть назву предмету для видалення: ")
            if delete_subject(subject_name):
                print(f"Предмет '{subject_name}' видалено.")
            else:
                print(f"Предмет з назвою '{subject_name}' не знайдено.")

        elif choice == '4':
            name = input("Введіть назву класу: ")
            students_count = int(input("Введіть кількість учнів у класі: "))
            teacher_name = input("Введіть ім'я вчителя класу: ")
            school_class = add_Class(name, students_count, teacher_name)
            if school_class:
                print(f"Клас '{name}' додано з вчителем '{teacher_name}' та кількістю учнів {students_count}.")
            else:
                print(f"Клас з назвою '{name}' вже існує або вчитель '{teacher_name}' не знайдений.")

        elif choice == '5':
            class_name = input("Введіть назву класу для оновлення: ")
            new_students_count = int(input("Введіть нову кількість учнів у класі: "))
            school_class = update_class_count(class_name, new_students_count)
            if school_class:
                print(f"Кількість учнів у класі '{class_name}' оновлено на {new_students_count}.")
            else:
                print(f"Клас з назвою '{class_name}' не знайдено.")


        elif choice == '6':
            class_name = input("Введіть назву класу для оновлення: ")
            new_teacher = input("Введіть нове ім'я вчителя класу: ")
            school_class = update_class_teacher(class_name, new_teacher)
            if school_class:
                print(f"Вчитель класу '{class_name}' оновлено на '{new_teacher}'.")
            else:
                print(f"Клас з назвою '{class_name}' не знайдено або такого вчителя не існує.")


        elif choice == '7':
            class_name = input("Введіть назву класу для видалення: ")
            if delete_class(class_name):
                print(f"Клас '{class_name}' видалено.")
            else:
                print(f"Клас з назвою '{class_name}' не знайдено.")

        elif choice == '8':
            name = input("Введіть ім'я вчителя: ")
            subject_name = input("Введіть назву предмету, який викладає вчитель: ")
            teacher = add_teacher(name, subject_name)
            if teacher:
                print(f"Вчителя '{name}' додано з предметом '{subject_name}'.")
            else:
                print(f"Вчитель з ім'ям '{name}' вже існує або предмет '{subject_name}' не знайдено.")

        elif choice == '9':
            name = input("Введіть ім'я студента: ")
            age = int(input("Введіть вік студента: "))
            class_name = input("Введіть назву класу студента: ")
            student = add_student(name, age, class_name)
            if student:
                print(f"Студента '{name}' додано до класу '{class_name}' віком {age}.")
            else:
                print(f"Клас з назвою '{class_name}' не знайдено.")

        elif choice == '10':
            class_name = input("Введіть назву класу для розкладу: ").strip()
            subject_name = input("Введіть назву предмету: ").strip()
            teacher_name = input("Введіть ім'я вчителя: ").strip()
            time_str = input("Введіть час уроку (формат YYYY-MM-DD HH:MM): ").strip()

            schedule = add_schedule(class_name, subject_name, teacher_name, time_str)

            if schedule:
                print(
                    f"Урок для класу '{class_name}' з предметом '{subject_name}' "
                    f"та вчителем '{teacher_name}' додано до розкладу на {schedule.time}."
                )
            else:
                print(" Не вдалося додати урок. Перевірте правильність введених даних.")


        elif choice == '11':
            student_name = input("Введіть ім'я студента: ")
            subject_name = input("Введіть назву предмету: ")
            grade_value = input("Введіть оцінку (наприклад, A, B, C): ")
            grade = add_grade(student_name, subject_name, grade_value)
            if grade:
                print(f"Оцінку '{grade_value}' додано студенту '{student_name}' з предмету '{subject_name}'.")
            else:
                print(f"Не вдалося додати оцінку. Перевірте правильність введених даних.")
        elif choice == '12':
            schedules = models.Schedule.objects.all()
            if schedules:
                print("Розклад уроків:")
                for sched in schedules:
                    print(f"Клас: {sched.class_name}, Предмет: {sched.subject.name}, Вчитель: {sched.teacher.name}, Час: {sched.time}")
            else:
                print("Розклад порожній.")
        elif choice == '13':
            student_name = input("Введіть ім'я студента для перегляду оцінок: ")
            try:
                student = models.Student.objects.get(name=student_name)
                grades = models.Grade.objects.filter(student=student)
                if grades:
                    print(f"Оцінки студента '{student_name}':")
                    for grade in grades:
                        print(f"Предмет: {grade.subject.name}, Оцінка: {grade.grade}")
                else:
                    print(f"У студента '{student_name}' немає оцінок.")
            except models.Student.DoesNotExist:
                print(f"Студент з ім'ям '{student_name}' не знайдений.")

        elif choice == '14':
            subjects = view_all_subjects()
            if subjects:
                print("Список всіх предметів:")
                for subject in subjects:
                    print(f"Предмет: {subject.name}, Вчитель: {subject.teacher}")
            else:
                print("Немає доступних предметів.")

        elif choice == '15':
            students = view_all_students()
            if students:
                print("Список всіх студентів:")
                for student in students:
                    print(f"Студент: {student.name}, Вік: {student.age}, Клас: {student.student_class.name}")
            else:
                print("Немає доступних студентів.")

        elif choice == '16':
            teachers = view_all_teachers()
            if teachers:
                print("Список всіх вчителів:")
                for teacher in teachers:
                    print(f"Вчитель: {teacher.name}, Предмет: {teacher.subject.name}")
            else:
                print("Немає доступних вчителів.")
                
        elif choice == '0':
            print("Вихід з програми. До побачення!")
            break
        else:
            print("Невірний вибір. Будь ласка, оберіть дію від 1 до 13.")
        
        cont = input("Продовжити? (y/n): ")
        if cont.lower() != 'y':
            print("Вихід з програми. До побачення!")
            break
        else:
            n = 1
        


if __name__ == "__main__":
    main()


    
    



