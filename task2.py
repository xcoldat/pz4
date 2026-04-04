import json
import os

FILENAME = 'task.json'

def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Ошибка загрузки: {e}. Создаём новый файл.")
        return []

def save_tasks(tasks):
    try:
        with open(FILENAME, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"Ошибка сохранения: {e}")

def generate_id(tasks):
    return max((task['id'] for task in tasks), default=0) + 1

def validate_priority(priority_str):
    try:
        priority = int(priority_str)
        if 1 <= priority <= 5:
            return priority
        print("Ошибка: Важность должна быть от 1 до 5.")
        return None
    except ValueError:
        print("Ошибка: Введите корректное число (1-5).")
        return None

def add_task(tasks):
    title = input("Название задачи: ").strip()
    description = input("Описание: ").strip()
    priority = validate_priority(input("Важность (1-5, где 1 - очень важно): ").strip())
    if priority is None:
        return
    new_task = {
        'id': generate_id(tasks),
        'title': title,
        'description': description,
        'completed': False,
        'priority': priority
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Задача #{new_task['id']} добавлена.")

def view_tasks(tasks):
    if not tasks:
        print("Задач нет.")
        return
    print("Список задач:")
    for t in tasks:
        status = "[Выполнена]" if t['completed'] else "[В процессе]"
        print(f"{t['id']}. {status} Важность: {t['priority']} | {t['title']} — {t['description']}")

def complete_task(tasks):
    try:
        task_id = int(input("Введите ID задачи для завершения: "))
        for task in tasks:
            if task['id'] == task_id:
                task['completed'] = True
                save_tasks(tasks)
                print(f"Задача #{task_id} отмечена как выполненная.")
                return
        print("Задача с таким ID не найдена.")
    except ValueError:
        print("Введите корректный числовой ID.")

def delete_task(tasks):
    try:
        task_id = int(input("Введите ID задачи для удаления: "))
        for i, task in enumerate(tasks):
            if task['id'] == task_id:
                confirm = input(f"Удалить задачу '{task['title']}'? (да/нет): ").lower()
                if confirm == 'да':
                    deleted = tasks.pop(i)
                    save_tasks(tasks)
                    print(f"Задача #{deleted['id']} удалена.")
                else:
                    print("Удаление отменено.")
                return
        print("Задача с таким ID не найдена.")
    except ValueError:
        print("Введите корректный числовой ID.")

def main():
    tasks = load_tasks()
    print("Менеджер задач запущен.")
    
    while True:
        print("Меню")
        print("1. Добавить задачу")
        print("2. Просмотреть задачи")
        print("3. Отметить задачу выполненной")
        print("4. Удалить задачу")
        print("5. Выйти")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("До свидания!")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()