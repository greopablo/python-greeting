class Model:
    def validate(self):
        return True

    def save(self):
        result = self.validate()
        if result is True:
            print("Данные прошли валидацию и сохранены")
        else:
            print(f"Ошибка: {result}")


class User(Model):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def validate(self):
        if self.name == "":
            return f"Ошибка: имя не может быть пустым"
        if "@" not in self.email:
            return f"email должен содержать @"
        return True


class Product(Model):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def validate(self):
        if self.price <= 0:
            return f"Цена должна быть положительной"
        return True


if __name__ == "__main__":
    print('\n"Программа валидации и проверки данных"\n')


print("Пример валидации: ")
valid_user = User("Мария", "maria@examole.com")
valid_user.save()
print()
