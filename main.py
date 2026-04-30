# Базовий список страв
menu = [
    {"name": "Борщ", "price": 120.0, "description": "Традиційний український"},
    {"name": "Кава", "price": 45.0, "description": "Арабіка 100%"}
]
def add_dish():
    name = input("Назва страви: ")
    price = float(input("Ціна: "))
    desc = input("Опис: ")
    menu.append({"name": name, "price": price, "description": desc})
    print("Страву додано!")

def show_menu():
    print("\n--- Поточне меню ---")
    for i, dish in enumerate(menu):
        print(f"{i+1}. {dish['name']} - {dish['price']} грн ({dish['description']})")

def delete_dish():
    show_menu()
    idx = int(input("Введіть номер страви для видалення: ")) - 1
    if 0 <= idx < len(menu):
        removed = menu.pop(idx)
        print(f"Видалено: {removed['name']}")

def show_total_price():
    
    total = sum(dish['price'] for dish in menu)
    print(f"\nЗагальна ціна всіх страв у меню: {total} грн")
    def main():
    while True:
        print("\n--- Система управління меню ---")
        print("1. Показати всі страви")
        print("2. Додати страву")
        print("3. Видалити страву")
        print("4. Показати загальну вартість")
        print("5. Вихід")
        
        choice = input("Оберіть дію: ")
        
        if choice == "1":
            show_menu()
        elif choice == "2":
            add_dish()
        elif choice == "3":
            delete_dish()
        elif choice == "4":
            show_total_price()
        elif choice == "5":
            break
        else:
            print("Невірний вибір!")

if __name__ == "__main__":
    main()
