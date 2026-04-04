import json
import os
import csv

FILENAME = 'students.json'

def load_students():
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Ошибка загрузки: {e}")
        return []

def save_students(students):
    try:
        with open(FILENAME, 'w', encoding='utf-8') as f:
            json.dump(students, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"Ошибка сохранения: {e}")

def generate_id(students):
    return max((s['id'] for s in students), default=0) + 1

def validate_age(age_str):
    try:
        age = int(age_str)
        if age > 16:
            return age
        print("Ошибка: Возраст должен быть больше 16.")
        return None
    except ValueError:
        print("Ошибка: Введите корректный возраст (число).")
        return None

def validate_grades(grades_str):
    try:
        grades = [int(g.strip()) for g in grades_str.split(',') if g.strip()]
        if all(2 <= g <= 5 for g in grades):
            return grades
        print("Ошибка: Оценки должны быть в диапазоне 2-5.")
        return None
    except ValueError:
        print("Ошибка: Введите оценки через запятую (числа 2-5).")
        return None

def add_student(students):
    name = input("Имя студента: ").strip()
    if not name:
        print("Ошибка: Имя не может быть пустым.")
        return
    
    age = validate_age(input("Возраст: ").strip())
    if age is None:
        return
    
    group = input("Группа: ").strip()
    grades_input = input("Оценки (через запятую, 2-5): ").strip()
    grades = validate_grades(grades_input)
    if grades is None:
        return
    
    new_student = {
        'id': generate_id(students),
        'name': name,
        'age': age,
        'group': group,
        'grades': grades
    }
    students.append(new_student)
    save_students(students)
    print(f"Студент #{new_student['id']} добавлен.")

def view_students(students):
    if not students:
        print("Список студентов пуст.")
        return
    print("Список студентов:")
    for s in students:
        print(f"{s['id']}. {s['name']}, {s['age']} лет, группа {s['group']}")

def search_student(students):
    query = input("Поиск (имя или группа): ").strip().lower()
    results = [s for s in students if query in s['name'].lower() or query in s['group'].lower()]
    if not results:
        print("Ничего не найдено.")
        return
    print(f"Найдено: {len(results)}")
    for s in results:
        print(f"{s['id']}. {s['name']}, группа {s['group']}")

def calculate_average(students):
    try:
        student_id = int(input("Введите ID студента: "))
        for s in students:
            if s['id'] == student_id:
                if not s['grades']:
                    print("Оценок нет.")
                else:
                    avg = sum(s['grades']) / len(s['grades'])
                    print(f"Средний балл {s['name']}: {avg:.2f}")
                return
        print("Студент с таким ID не найден.")
    except ValueError:
        print("Ошибка: Введите корректный числовой ID.")

def add_grades_to_student(students):
    try:
        student_id = int(input("Введите ID студента: "))
        for s in students:
            if s['id'] == student_id:
                print(f"Студент: {s['name']}, текущие оценки: {s['grades']}")
                grades_input = input("Введите новые оценки (через запятую, 2-5): ").strip()
                new_grades = validate_grades(grades_input)
                if new_grades is None:
                    return
                s['grades'].extend(new_grades)
                save_students(students)
                print(f"Добавлено оценок: {len(new_grades)}. Всего оценок: {len(s['grades'])}")
                avg = sum(s['grades']) / len(s['grades'])
                print(f"Новый средний балл: {avg:.2f}")
                return
        print("Студент с таким ID не найден.")
    except ValueError:
        print("Ошибка: Введите корректный числовой ID.")

def export_to_csv(students):
    filename = input("Имя CSV-файла для экспорта: ").strip()
    if not filename.endswith('.csv'):
        filename += '.csv'
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Имя', 'Возраст', 'Группа', 'Оценки', 'Средний балл'])
            for s in students:
                avg = sum(s['grades']) / len(s['grades']) if s['grades'] else ''
                writer.writerow([s['id'], s['name'], s['age'], s['group'], 
                               ', '.join(map(str, s['grades'])), f'{avg:.2f}' if avg else ''])
        print(f"Данные экспортированы в {filename}")
    except IOError as e:
        print(f"Ошибка экспорта: {e}")

def main():
    students = load_students()
    print("Система учёта студентов запущена.")
    
    while True:
        print("Меню")
        print("1. Добавить студента")
        print("2. Просмотреть всех")
        print("3. Поиск по имени/группе")
        print("4. Рассчитать средний балл")
        print("5. Добавить оценки студенту")
        print("6. Экспорт в CSV")
        print("7. Выйти")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            calculate_average(students)
        elif choice == '5':
            add_grades_to_student(students)
        elif choice == '6':
            export_to_csv(students)
        elif choice == '7':
            print("До свидания!")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()