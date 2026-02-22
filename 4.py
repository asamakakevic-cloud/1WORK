while True:
    a = input("Введите число: → ")

    if a == "exit":
        print("Выход из программы...")
        break

    if a.lstrip('-').isdigit() and a != '-':
        if a[0] == '-':
            print(f"В этом числе {len(a) - 1} цифр.")
        else:
            print(f"В этом числе {len(a)} цифр.")
    else:
        print("Ошибка: данные не являются числом.")