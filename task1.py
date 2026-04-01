import os

def main():
    filename = input("Введите имя файла: ").strip()
    while True:
        try:
            with open(filename, mode='a+', encoding='utf-8') as file:
                print("1. Добавить строку")
                print("2. Выйти")
                choice = input("Выберите действие: ").strip()
                
                if choice == '1':
                    line = input("Введите строку: ")
                    file.write(line + '\n') 
                    file.seek(0)  
                    print("\nТекущее содержимое файла:")
                    print(file.read())
                    
                elif choice == '2':
                    print("Завершение работы.")
                    break
                else:
                    print("Неверный выбор. Попробуйте снова.")
        except PermissionError:
            print(f"Ошибка: нет прав доступа к файлу '{filename}'")
            break
        except UnicodeDecodeError:
            print(f"Ошибка: проблема с кодировкой файла")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            break

if __name__ == "__main__":
    main()