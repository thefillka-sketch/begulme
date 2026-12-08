while True:
    password = input("Введите пароль: ")
    if len(password) < 8 and "_, -, ()" not in password:
        print("Пароль слишком короткий или ненадежный")
    else:
        print("Пароль надежный")
        break
