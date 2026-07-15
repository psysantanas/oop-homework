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
# === ДЕМОНСТРАЦИОННЫЙ БЛОК (полевые испытания) ===
if __name__ == "__main__":
    print("=== Создание по 2 экземпляра каждого класса ===\n")

    # 2 студента
    student1 = Student('Ruoy', 'Eman', 'M')
    student1.courses_in_progress = ['Python']
    student1.finished_courses = ['Введение в программирование']

    student2 = Student('Алёхина', 'Ольга', 'Ж')
    student2.courses_in_progress = ['Python', 'Java']

    # 2 лектора
    lecturer1 = Lecturer('Иван', 'Иванов')
    lecturer1.courses_attached = ['Python']

    lecturer2 = Lecturer('Сергей', 'Сергеев')
    lecturer2.courses_attached = ['Python', 'Java']

    # 2 эксперта (Reviewer)
    reviewer1 = Reviewer('Пётр', 'Петров')
    reviewer1.courses_attached = ['Python']

    reviewer2 = Reviewer('Анна', 'Сидорова')
    reviewer2.courses_attached = ['Java', 'Python']

    print("✅ Объекты созданы\n")

    # Выставление оценок
    print("=== Выставление оценок ===")
    reviewer1.rate_hw(student1, 'Python', 10)
    reviewer1.rate_hw(student1, 'Python', 9)
    reviewer1.rate_hw(student2, 'Python', 8)
    reviewer2.rate_hw(student2, 'Java', 9)

    student1.rate_lecture(lecturer1, 'Python', 7)
    student2.rate_lecture(lecturer1, 'Python', 6)
    student2.rate_lecture(lecturer2, 'Java', 9)
    print("✅ Оценки выставлены\n")

    # __str__
    print("=== Проверка __str__ ===")
    print(reviewer1)
    print("-" * 40)
    print(lecturer1)
    print("-" * 40)
    print(student1)
    print("-" * 40)
    print(student2)
    print()

    # Сравнение
    print("=== Сравнение (полиморфизм) ===")
    print(f"student1 > student2: {student1 > student2}")
    print(f"lecturer2 > lecturer1: {lecturer2 > lecturer1}")
    print()

    # Средние оценки
    print("=== Средние оценки по курсу ===")
    print(f"Студенты по Python: {average_student_grade([student1, student2], 'Python'):.1f}")
    print(f"Лекторы по Python: {average_lecturer_grade([lecturer1, lecturer2], 'Python'):.1f}")

    print("\n=== Все требования задания выполнены ===")