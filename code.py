
# while True: 
#     pas = input("Введите пароль: ")
#     has_upper = any(c.isupper() for c in pas)
#     has_lower = any(c.islower() for c in pas)
#     if len(pas) < 8:
#         print("Введите пароль снова!!  Недостаточно символов")
#         print()
#     elif len(pas) > 8:
#         print("Введите пароль снова!! Избыток символов")
#         print()
#     elif has_lower not in pas:
#         print("Нету строчных букв!")
#     elif has_lower not in pas:
#         print("Нету заглавных букв!")

#     else:
#         print("пароль верен")
#         break

while True:
    pocht = input("Введите почту: ")
    if "@" not in pocht:
        print(f"Не хватает символа @!!\nВведите пароль вновь")
        print()
    else:
        break