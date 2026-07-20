class AverageGradeMixin:
    """Общая логика подсчёта среднего балла по словарю {курс: [оценки]}."""

    def average_grade(self, grades):
        all_grades = [grade for course_grades in grades.values()
                      for grade in course_grades]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)


class Student(AverageGradeMixin):
    """Студент: проходит курсы и оценивает лекции своих лекторов."""

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_hw_lecturer(self, lecturer, course, grade):
        """Поставить лектору оценку за лекцию по курсу.

        Оценка ставится, только если:
            - lecturer действительно является Lecturer;
            - курс есть в courses_in_progress студента;
            - курс есть в courses_attached лектора.
        В остальных случаях выводится сообщение об ошибке.
        """
        if not isinstance(lecturer, Lecturer):
            print('Ошибка: можно оценивать только объект класса Lecturer')
            return

        if course not in self.courses_in_progress:
            print(f'Ошибка: студент не изучает курс "{course}"')
            return

        if course not in lecturer.courses_attached:
            print(f'Ошибка: лектор не ведёт курс "{course}"')
            return

        lecturer.grades.setdefault(course, []).append(grade)

    def __str__(self):
        avg = self.average_grade(self.grades)
        courses_in_progress = ', '.join(self.courses_in_progress) or 'нет'
        finished_courses = ', '.join(self.finished_courses) or 'нет'
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {avg:.1f}\n'
            f'Курсы в процессе изучения: {courses_in_progress}\n'
            f'Завершенные курсы: {finished_courses}'
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade(self.grades) < other.average_grade(other.grades)

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade(self.grades) == other.average_grade(other.grades)


class Mentor:
    """Базовый класс наставника: хранит общие имя/фамилию/курсы."""

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor, AverageGradeMixin):
    """Лектор читает лекции и получает от студентов оценки за них."""

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        avg = self.average_grade(self.grades)
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за лекции: {avg:.1f}'
        )

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade(self.grades) < other.average_grade(other.grades)

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade(self.grades) == other.average_grade(other.grades)


class Reviewer(Mentor):
    """Эксперт проверяет домашние задания студентов и ставит оценки."""

    def rate_hw(self, student, course, grade):
        """Поставить студенту оценку за домашнее задание по курсу.

        Оценка ставится, только если:
            - student действительно является Student;
            - курс есть в courses_attached эксперта;
            - курс есть в courses_in_progress студента.
        В остальных случаях выводится сообщение об ошибке.
        """
        if not isinstance(student, Student):
            print('Ошибка: можно оценивать только объект класса Student')
            return

        if course not in self.courses_attached:
            print(f'Ошибка: эксперт не ведёт курс "{course}"')
            return

        if course not in student.courses_in_progress:
            print(f'Ошибка: студент не изучает курс "{course}"')
            return

        student.grades.setdefault(course, []).append(grade)

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


def average_hw_grade(students, course):
    """Средняя оценка за домашние задания по курсу среди списка студентов."""
    all_grades = [grade for student in students
                  for grade in student.grades.get(course, [])]
    return sum(all_grades) / len(all_grades) if all_grades else 0


def average_lecture_grade(lecturers, course):
    """Средняя оценка за лекции по курсу среди списка лекторов."""
    all_grades = [grade for lecturer in lecturers
                  for grade in lecturer.grades.get(course, [])]
    return sum(all_grades) / len(all_grades) if all_grades else 0


if __name__ == '__main__':
    # --- создаём студентов ---
    student1 = Student('Иван', 'Иванов', 'M')
    student1.courses_in_progress = ['Python', 'Git']
    student1.finished_courses = ['Введение в программирование']

    student2 = Student('Ольга', 'Алёхина', 'Ж')
    student2.courses_in_progress = ['Python', 'Java']

    # --- создаём лекторов ---
    lecturer1 = Lecturer('Пётр', 'Петров')
    lecturer1.courses_attached = ['Python']

    lecturer2 = Lecturer('Сергей', 'Сергеев')
    lecturer2.courses_attached = ['Python', 'Java']

    # --- создаём экспертов ---
    reviewer1 = Reviewer('Анна', 'Сидорова')
    reviewer1.courses_attached = ['Python']

    reviewer2 = Reviewer('Мария', 'Кузнецова')
    reviewer2.courses_attached = ['Java']

    print('=== Штатные случаи: оценки ставятся успешно ===')
    reviewer1.rate_hw(student1, 'Python', 10)
    reviewer1.rate_hw(student1, 'Python', 9)
    reviewer1.rate_hw(student2, 'Python', 8)
    reviewer2.rate_hw(student2, 'Java', 9)

    student1.rate_hw_lecturer(lecturer1, 'Python', 8)
    student2.rate_hw_lecturer(lecturer2, 'Java', 10)
    print('Оценки успешно выставлены.\n')

    print('=== Случаи, когда оценку поставить нельзя ===')
    print('1) Передан объект неверного типа вместо студента:')
    reviewer1.rate_hw(lecturer1, 'Python', 5)

    print('2) Передан объект неверного типа вместо лектора:')
    student1.rate_hw_lecturer(reviewer1, 'Python', 5)

    print('3) Эксперт не ведёт этот курс:')
    reviewer1.rate_hw(student2, 'Java', 7)

    print('4) Лектор не ведёт этот курс:')
    student2.rate_hw_lecturer(lecturer1, 'Java', 8)

    print('5) Студент не изучает этот курс сейчас:')
    reviewer2.rate_hw(student1, 'Java', 6)
    print()

    print('=== Вывод информации об объектах ===')
    print(student1, end='\n\n')
    print(student2, end='\n\n')
    print(lecturer1, end='\n\n')
    print(lecturer2, end='\n\n')
    print(reviewer1, end='\n\n')

    print('=== Сравнение студентов и лекторов между собой ===')
    print('Средняя оценка student1 меньше, чем у student2:',
          student1 < student2)
    print('Средняя оценка lecturer1 меньше, чем у lecturer2:',
          lecturer1 < lecturer2)
    print()

    print('=== Средний балл по курсу среди списка студентов/лекторов ===')
    print('Средний балл за ДЗ по Python (все студенты):',
          average_hw_grade([student1, student2], 'Python'))
    print('Средний балл за лекции по Python (все лекторы):',
          average_lecture_grade([lecturer1, lecturer2], 'Python'))