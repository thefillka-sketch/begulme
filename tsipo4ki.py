warehouses = {
    "Центральный склад": {
        "Яблоки": {"quantity": 2, "price": 120.0},
        "Молоко": {"quantity": 1, "price": 95.0},
        "Кофе": {"quantity": 3, "price": 450.0},
    },
    "Южный склад": {
        "Хлеб": {"quantity": 5, "price": 50.0},
        "Яблоки": {"quantity": 3, "price": 120.0},
        "Сыр": {"quantity": 2, "price": 320.0},
    },
    "Северный склад": {
        "Шоколад": {"quantity": 10, "price": 110.0},
        "Молоко": {"quantity": 4, "price": 95.0},
    },
}

cart = {}


def show_warehouses(warehouses_dict: dict) -> None:
    print("\n=== Остатки на складах ===")
    for wh_name, items in warehouses_dict.items():
        print(f"[{wh_name}]")
        if not items:
            print("  (пусто)")
            continue
        for item_name, info in items.items():
            print(f"  - {item_name}: {info['quantity']} шт. (цена: {info['price']} руб.)")
    print("==========================\n")


def find_product_in_warehouses(warehouses_dict: dict, name: str) -> str | None:
    for wh_name, items in warehouses_dict.items():
        if name in items and items[name]["quantity"] > 0:
            return wh_name
    return None


def add_item(cart_dict: dict, warehouses_dict: dict, name: str, count: int = 1) -> None:
    if count <= 0:
        print("Количество должно быть больше нуля.")
        return

    added_count = 0
    for _ in range(count):
        wh_name = find_product_in_warehouses(warehouses_dict, name)
        if not wh_name:
            break

        item_info = warehouses_dict[wh_name][name]
        price = item_info["price"]
        item_info["quantity"] -= 1

        if item_info["quantity"] == 0:
            del warehouses_dict[wh_name][name]

        if name in cart_dict:
            cart_dict[name]["count"] += 1
            cart_dict[name]["sources"].append(wh_name)
        else:
            cart_dict[name] = {
                "price": price,
                "count": 1,
                "sources": [wh_name],
            }
        added_count += 1

    if added_count == 0:
        print(f"Товара '{name}' нет в наличии ни на одном складе.")
    elif added_count < count:
        print(
            f"Товар '{name}' добавлен не полностью: {added_count} из {count} шт. "
            f"(на складах закончился)."
        )
    else:
        print(f"Товар '{name}' ({added_count} шт.) успешно добавлен в корзину.")


def remove_item(
    cart_dict: dict, warehouses_dict: dict, name: str, count: int | None = None
) -> None:
    if name not in cart_dict:
        print(f"Товар '{name}' не найден в корзине.")
        return

    current_count = cart_dict[name]["count"]
    price = cart_dict[name]["price"]

    if count is None or count >= current_count:
        to_remove = current_count
    elif count <= 0:
        print("Количество для удаления должно быть больше нуля.")
        return
    else:
        to_remove = count

    for _ in range(to_remove):
        source_wh = cart_dict[name]["sources"].pop()
        if source_wh not in warehouses_dict:
            warehouses_dict[source_wh] = {}

        if name in warehouses_dict[source_wh]:
            warehouses_dict[source_wh][name]["quantity"] += 1
        else:
            warehouses_dict[source_wh][name] = {"quantity": 1, "price": price}

    cart_dict[name]["count"] -= to_remove
    if cart_dict[name]["count"] == 0:
        del cart_dict[name]
        print(f"Товар '{name}' полностью удален из корзины и возвращен на склады.")
    else:
        print(f"Из корзины убрано {to_remove} шт. товара '{name}' (возвращено на склад).")


def apply_promo_code(cart_dict: dict, code: str) -> float:
    promo_codes = {
        "SALE10": 0.10,
        "VIP20": 0.20,
        "HALF50": 0.50,
    }
    discount = promo_codes.get(code.upper(), 0.0)
    if discount > 0:
        print(f"Промокод '{code.upper()}' применен! Скидка: {int(discount * 100)}%.")
    else:
        print(f"Промокод '{code}' недействителен.")
    return discount


def show_cart(cart_dict: dict, discount: float = 0.0) -> None:
    if not cart_dict:
        print("\nКорзина пуста.\n")
        return

    print("\n--- Ваша корзина ---")
    total_price = 0.0
    for name, info in cart_dict.items():
        item_total = info["price"] * info["count"]
        sources_str = ", ".join(set(info["sources"]))
        print(
            f"- {name}: {info['price']} руб. x {info['count']} шт. = {item_total} руб. "
            f"[склады: {sources_str}]"
        )
        total_price += item_total

    if discount > 0:
        discount_amount = round(total_price * discount, 2)
        final_price = round(total_price - discount_amount, 2)
        print(f"Сумма без скидки: {total_price} руб.")
        print(f"Скидка: -{discount_amount} руб.")
        print(f"Итого к оплате: {final_price} руб.\n")
    else:
        print(f"Итого: {total_price} руб.\n")


def checkout(cart_dict: dict, user_balance: float, discount: float = 0.0) -> float:
    if not cart_dict:
        print("Невозможно оформить заказ: корзина пуста.")
        return user_balance

    total = sum(info["price"] * info["count"] for info in cart_dict.values())
    final_total = round(total * (1 - discount), 2)

    if user_balance < final_total:
        print(
            f"Недостаточно средств для оплаты. Нужно: {final_total} руб., "
            f"на балансе: {user_balance} руб."
        )
        return user_balance

    user_balance = round(user_balance - final_total, 2)
    cart_dict.clear()
    print(f"Заказ успешно оформлен на сумму {final_total} руб.! Остаток на счете: {user_balance} руб.")
    return user_balance


def run_interactive_menu() -> None:
    balance = 2500.0
    current_discount = 0.0

    while True:
        print("1. Показать склады")
        print("2. Добавить товар в корзину")
        print("3. Удалить товар из корзины")
        print("4. Показать корзину")
        print("5. Ввести промокод")
        print("6. Оформить заказ")
        print("0. Выход")
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_warehouses(warehouses)
        elif choice == "2":
            name = input("Введите название товара: ").strip()
            count_str = input("Введите количество (по умолчанию 1): ").strip()
            count = int(count_str) if count_str.isdigit() else 1
            add_item(cart, warehouses, name, count)
        elif choice == "3":
            name = input("Введите название товара: ").strip()
            count_str = input("Сколько удалить (оставьте пустым, чтобы удалить всё): ").strip()
            count = int(count_str) if count_str.isdigit() else None
            remove_item(cart, warehouses, name, count)
        elif choice == "4":
            show_cart(cart, current_discount)
        elif choice == "5":
            code = input("Введите промокод: ").strip()
            current_discount = apply_promo_code(cart, code)
        elif choice == "6":
            balance = checkout(cart, balance, current_discount)
            current_discount = 0.0
        elif choice == "0":
            print("Работа завершена.")
            break
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    show_warehouses(warehouses)

    add_item(cart, warehouses, "Яблоки", 4)
    add_item(cart, warehouses, "Молоко", 2)
    add_item(cart, warehouses, "Кофе", 1)
    add_item(cart, warehouses, "Бананы", 1)

    show_cart(cart)
    show_warehouses(warehouses)

    remove_item(cart, warehouses, "Яблоки", 2)
    show_cart(cart)
    show_warehouses(warehouses)

    discount = apply_promo_code(cart, "SALE10")
    show_cart(cart, discount)

    user_money = 1500.0
    user_money = checkout(cart, user_money, discount)
    show_cart(cart)
