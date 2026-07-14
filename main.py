class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """Метод выставления оценки лектору (только для Lecturer)."""
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        avg_hw = self._average_grade(self.grades)
        courses_in = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет'
        finished = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_hw:.1f}\n"
                f"Курсы в процессе изучения: {courses_in}\n"
                f"Завершенные курсы: {finished}")

    def _average_grade(self, grades_dict):
        """Вспомогательный метод для расчёта средней оценки."""
        total = sum(sum(grades) for grades in grades_dict.values())
        count = sum(len(grades) for grades in grades_dict.values())
        return total / count if count > 0 else 0

    # Сравнение студентов по средней оценке за ДЗ
    def __lt__(self, other):
        if isinstance(other, Student):
            return self._average_grade(self.grades) < other._average_grade(other.grades)
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self._average_grade(self.grades) <= other._average_grade(other.grades)
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self._average_grade(self.grades) == other._average_grade(other.grades)
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self._average_grade(self.grades) > other._average_grade(other.grades)
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self._average_grade(self.grades) >= other._average_grade(other.grades)
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # оценки от студентов

    def __str__(self):
        avg_lect = self._average_grade(self.grades)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_lect:.1f}")

    def _average_grade(self, grades_dict):
        total = sum(sum(grades) for grades in grades_dict.values())
        count = sum(len(grades) for grades in grades_dict.values())
        return total / count if count > 0 else 0

    # Сравнение лекторов по средней оценке за лекции
    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self._average_grade(self.grades) < other._average_grade(other.grades)
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self._average_grade(self.grades) <= other._average_grade(other.grades)
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self._average_grade(self.grades) == other._average_grade(other.grades)
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self._average_grade(self.grades) > other._average_grade(other.grades)
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self._average_grade(self.grades) >= other._average_grade(other.grades)
        return NotImplemented


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        """Выставление оценки студенту за домашнее задание."""
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


# Функции для подсчёта средних оценок
def average_student_grade(students, course):
    """Средняя оценка всех студентов по конкретному курсу."""
    total = 0
    count = 0
    for student in students:
        if course in student.grades:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    return total / count if count > 0 else 0


def average_lecturer_grade(lecturers, course):
    """Средняя оценка всех лекторов по конкретному курсу."""
    total = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return total / count if count > 0 else 0


# === Тестирование (полевые испытания) ===
if __name__ == "__main__":
    # Задание 1 + проверка наследования
    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    print(isinstance(lecturer, Mentor))      # True
    print(isinstance(reviewer, Mentor))      # True
    print(lecturer.courses_attached)         # []
    print(reviewer.courses_attached)         # []

    # Задание 2
    student = Student('Алёхина', 'Ольга', 'Ж')
    student.courses_in_progress += ['Python', 'Java']
    lecturer.courses_attached += ['Python', 'C++']
    reviewer.courses_attached += ['Python', 'C++']

    print(student.rate_lecture(lecturer, 'Python', 7))   # None
    print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
    print(student.rate_lecture(lecturer, 'C++', 8))      # Ошибка
    print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
    print(lecturer.grades)                               # {'Python': [7]}

    # Дополнительные тесты
    reviewer.rate_hw(student, 'Python', 10)
    reviewer.rate_hw(student, 'Python', 9)

    # Задание 3 — __str__
    print("\n=== __str__ ===")
    print(reviewer)
    print(lecturer)
    print(student)

    # Сравнения
    lecturer2 = Lecturer('Сергей', 'Сергеев')
    lecturer2.courses_attached += ['Python']
    student.rate_lecture(lecturer2, 'Python', 10)

    print("\nСравнение лекторов (Иван < Сергей):", lecturer < lecturer2)  # True

    # Задание 4
    student2 = Student('Ruoy', 'Eman', 'M')
    student2.courses_in_progress += ['Python']
    reviewer.rate_hw(student2, 'Python', 8)

    print("\nСредняя оценка студентов по Python:", average_student_grade([student, student2], 'Python'))
    print("Средняя оценка лекторов по Python:", average_lecturer_grade([lecturer, lecturer2], 'Python'))