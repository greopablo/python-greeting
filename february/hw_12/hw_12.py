class Employee:
    _storage = {}

    def __init__(self, id, name, salary):
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

        if not name or not str(name).strip():
            raise ValueError("Имя не может быть пустым")

        if not isinstance(salary, (int, float)):
            raise TypeError("Зарплата должна быть числом")
        if salary < 0:
            raise ValueError("Зарплата не может быть отрицательной")

        self._id = id
        self._name = str(name).strip()
        self._salary = float(salary)

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not str(value).strip():
            raise ValueError("Имя не может быть пустым")
        self._name = str(value).strip()

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Зарплата должна быть числом")
        if value < 0:
            raise ValueError("Зарплата не может быть отрицательной")
        self._salary = float(value)

    def save(self):
        if self._id in self._storage:
            print(f"Внимание: сотрудник с ID={self._id} уже существует, обновление...")

        self._storage[self._id] = self
        print(
            f"Сотрудник сохранен: ID={self._id}, Имя='{self._name}', Зарплата={self._salary}"
        )
        return True

    @classmethod
    def get(cls, id):
        if id in cls._storage:
            return cls._storage[id]
        else:
            print(f"Сотрудник с ID={id} не найден")
            return None

    @classmethod
    def get_all(cls):
        return list(cls._storage.values())

    @classmethod
    def delete(cls, id):
        if id in cls._storage:
            deleted = cls._storage.pop(id)
            print(f"Сотрудник удален: ID={id}, Имя='{deleted.name}'")
            return True
        else:
            print(f"Сотрудник с ID={id} не найден")
            return False

    def __str__(self):

        return f"Employee(ID={self._id}, Имя='{self._name}', Зарплата={self._salary})"

    def to_dict(self):
        return {
            "id": self._id,
            "name": self._name,
            "salary": self._salary,
            "type": self.__class__.__name__,
        }


class Manager(Employee):
    def __init__(self, id, name, salary, department):
        super().__init__(id, name, salary)

        if not department or not str(department).strip():
            raise ValueError("Отдел не может быть пустым")

        self._department = str(department).strip()

    @property
    def department(self):
        return self._department

    @department.setter
    def department(self, value):
        if not value or not str(value).strip():
            raise ValueError("Отдел не может быть пустым")
        self._department = str(value).strip()

    def assign_task(self, task):
        if not task or not str(task).strip():
            raise ValueError("Задача не может быть пустой")

        task_text = str(task).strip()
        print(
            f"{self._name} (менеджер отдела {self._department}) назначена задача: {task_text}"
        )
        return True

    def __str__(self):
        return f"Manager(ID={self._id}, Имя='{self._name}', Зарплата={self._salary}, Отдел='{self._department}')"

    def to_dict(self):
        data = super().to_dict()
        data["department"] = self._department
        return data
