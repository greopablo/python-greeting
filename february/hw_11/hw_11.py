class Student:
    def __init__(self, id, name, grade):
        self._id = id
        self._name = name
        self._grade = grade

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @property
    def grade(self):
        return self._grade

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Имя не может быть пустым")
        self._name = value

    @grade.setter
    def grade(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Оценка должна быть числом")
        if value < 0 or value > 100:
            raise ValueError("Оценка должна быть в диапазоне от 0 до 100")
        self._grade = value

    def save(self):
        print(
            f"Сохранение студента: ID={self._id}, Имя={self._name}, Оценка={self._grade}"
        )


student = Student(1, "Иван Иванов", 85)
student.name = ""
student.grade = 150
student.save()
