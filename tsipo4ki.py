
cart = {}


def add_item(cart_dict: dict, name: str, price: float) -> None:
    """Добавляет товар в корзину или обновляет его цену."""
    cart_dict[name] = price
    print(f"Товар '{name}' (цена: {price} руб.) добавлен в корзину.")


def remove_item(cart_dict: dict, name: str) -> None:
    """Удаляет товар из корзины по названию."""
    if name in cart_dict:
        del cart_dict[name]
        print(f"Товар '{name}' удален из корзины.")
    else:
        print(f"Товар '{name}' не найден в корзине.")


def show_cart(cart_dict: dict) -> None:
    """Выводит все товары из корзины и их общую стоимость."""
    if not cart_dict:
        print("Корзина пуста.")
        return

    print("\n--- Ваша корзина ---")
    total_price = 0
    for name, price in cart_dict.items():
        print(f"- {name}: {price} руб.")
        total_price += price
    print(f"Итого: {total_price} руб.\n")



if __name__ == "__main__":
    add_item(cart, "Яблоки", 120)
    add_item(cart, "Молоко", 95)
    add_item(cart, "Хлеб", 50)

    show_cart(cart)

    remove_item(cart, "Молоко")
    remove_item(cart, "Сыр") 

    show_cart(cart)
