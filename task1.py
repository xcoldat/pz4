import os

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filename = input("Введите имя файла: ").strip()
    filepath = os.path.join(script_dir, filename)
    
    print(f"Полный путь к файлу: {filepath}")
    
    while True:
        print("Меню")
        print("1. Добавить строку")
        print("2. Просмотреть содержимое")
        print("3. Удалить файл")
        print("4. Выйти")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == '1':
            line = input("Введите строку: ")
            try:
                with open(filepath, 'a', encoding='utf-8') as file:
                    file.write(line + '\n')
                print("Строка записана успешно.")
                
                with open(filepath, 'r', encoding='utf-8') as file:
                    print("\nСодержимое файла:")
                    print(file.read())
            except Exception as e:
                print(f"Критическая ошибка: {e}")
                
        elif choice == '2':
            try:
                if os.path.exists(filepath):
                    with open(filepath, 'r', encoding='utf-8') as file:
                        print("\nСодержимое файла:")
                        print(file.read())
                else:
                    print("Файл физически не найден по указанному пути.")
            except Exception as e:
                print(f"Критическая ошибка: {e}")
                
        elif choice == '3':
            try:
                if os.path.exists(filepath):
                    os.remove(filepath)
                    print("Файл удалён.")
                    break
                else:
                    print("Файл не найден.")
            except Exception as e:
                print(f"Критическая ошибка: {e}")
                
        elif choice == '4':
            print("Завершение работы...")
            break

if __name__ == "__main__":
    main()