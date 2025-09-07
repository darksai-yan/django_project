import django_setup

from project import models
from func import *
from datas import *

def main():
    while True:
        print("Вас вітає шкільна система управління!")
        n = 1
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
            n = 0
        choice = input("Введіть номер дії (1-9): ")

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

        else:
            print("Невірний вибір. Будь ласка, оберіть дію від 1 до 9.")
        
        n = 1


if __name__ == "__main__":
    main()


    
    



