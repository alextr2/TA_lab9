numbers = []   

while True:
    print("\nМеню:")
    print("1 - додати елемент в початок списку")
    print("2 - видалити елемент з початку списку")
    print("3 - показати останній елемент списку")
    print("4 - показати весь список")
    print("5 - вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        value = int(input("Введіть число: "))
        numbers.insert(0, value)              

    elif choice == "2":
        if numbers:
            removed = numbers.pop(0)          
            print("Видалено:", removed)
        else:
            print("Список порожній, нічого видаляти.")

    elif choice == "3":
        if numbers:
            last = numbers[-1]               
            print("Останній елемент:", last)
        else:
            print("Список порожній.")

    elif choice == "4":
        print("Поточний список:", numbers)

    elif choice == "5":
        break
    else:
        print("Невірний пункт меню.")
