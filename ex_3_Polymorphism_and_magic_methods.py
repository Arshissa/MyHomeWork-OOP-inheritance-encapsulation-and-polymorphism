class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecture, course, grade):
        if isinstance(lecture, Lecturer) and course in self.courses_in_progress and course in lecture.courses_attached:
            if course in lecture.grades:
                lecture.grades[course] += [grade]
            else:
                lecture.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):

        agh = self.agh_grades()
        return (f'\nИмя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {agh}\n'
                f'Курсы в процессе изучения: {self.courses_in_progress}\n'
                f'Завершенные курсы: {self.finished_courses}\n')

    def agh_grades(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades += course_grades
        return round(sum(all_grades) / len(all_grades), 2) if all_grades else 0

    def __lt__(self, other):   # для оператора <
        if isinstance(other, Student):
            return self.agh_grades() < other.agh_grades()
        return NotImplemented

    def __gt__(self, other):   # для оператора >
        if isinstance(other, Student):
            return self.agh_grades() > other.agh_grades()
        return NotImplemented

    def __eq__(self, other):   # для оператора ==
        if isinstance(other, Student):
            return self.agh_grades() == other.agh_grades()
        return NotImplemented

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        self.grades = {}

    def __str__(self):
        agh_lecturer = self.agh_grades()
        return (f'\nИмя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {agh_lecturer}\n')

    def agh_grades(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades += course_grades
        return round(sum(all_grades) / len(all_grades), 2) if list(all_grades) else 0

    def __eq__(self, other):  # для оператора ==
        if isinstance(other, Lecturer):
            return self.agh_grades() == other.agh_grades()
        return NotImplemented

    def __lt__(self, other):  # для оператора <
        if isinstance(other, Lecturer):
            return self.agh_grades() < other.agh_grades()
        return NotImplemented

    def __gt__(self, other):   # для оператора >
        if isinstance(other, Lecturer):
            return self.agh_grades() > other.agh_grades()
        return NotImplemented


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f'\nИмя: {self.name}\n'
                f'Фамилия: {self.surname}\n')


lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Git']
student.finished_courses += ['Введение в программирование']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'Git']

reviewer.rate_hw(student, 'Python', 9)
reviewer.rate_hw(student, 'Git', 6)

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

print(lecturer)
print(reviewer)
print(student)

