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

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.agh_grades() < other.agh_grades()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.agh_grades() > other.agh_grades()
        return NotImplemented

    def __eq__(self, other):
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
        return round(sum(all_grades) / len(all_grades), 2) if all_grades else 0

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


def average_hw_grade_students(students, course):
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades += student.grades[course]
    return round(sum(total_grades) / len(total_grades), 2) if total_grades else 0

def average_lecture_grade_lecturers(lecturers, course):
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades += lecturer.grades[course]
    return round(sum(total_grades) / len(total_grades), 2) if total_grades else 0


student_1 = Student('Вася', 'Пупкин', 'м')
student_2 = Student('Олечка', 'Бузова', 'д')
student_1.courses_in_progress = ['Java', 'C++', 'Python']
student_2.courses_in_progress = ['Java', 'C++', 'Python']
student_1.finished_courses = ['Git', 'Введение в программирование']
student_2.finished_courses = ['Git', 'Введение в программирование']

lecturer_1 = Lecturer('Николай', 'Гоголь')
lecturer_2 = Lecturer('Иван', 'Ктулху')
lecturer_1.courses_attached = ['Python', 'Git', 'SQL']
lecturer_2.courses_attached = ['Java', 'C++']

reviewer_1 = Reviewer('Мария', 'Мурзилка')
reviewer_2 = Reviewer('Филипп', 'Киркоров')
reviewer_1.courses_attached = ['Python', 'SQL', 'C++']
reviewer_2.courses_attached = ['Java', 'Git']

reviewer_1.rate_hw(student_1, 'Python', 7)
reviewer_1.rate_hw(student_2, 'Python', 9)
reviewer_2.rate_hw(student_2, 'Java', 10)
reviewer_2.rate_hw(student_1, 'Java', 8)

student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_2, 'C++', 7)
student_2.rate_lecture(lecturer_1, 'Python', 9)
student_2.rate_lecture(lecturer_2, 'Java', 8)

print('student_1 > student_2:', student_1 > student_2)
print('lecturer_1 > lecturer_2:', lecturer_1 > lecturer_2)

print('Средняя оценка студентов по Python:', average_hw_grade_students([student_1, student_2], 'Python'))
print('Средняя оценка лекторов по Java:', average_lecture_grade_lecturers([lecturer_1, lecturer_2], 'Java'))

print(lecturer_1, lecturer_2)
print(reviewer_1, reviewer_2)
print(student_1, student_2)

print('Оценки лектора 1:', lecturer_1.grades)
print('Оценки лектора 2:',lecturer_2.grades)