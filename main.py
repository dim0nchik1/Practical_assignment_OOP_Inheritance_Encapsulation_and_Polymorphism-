class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.average_rating = float()

    def add_course(self, course_name):
        self.courses_in_progress.append(course_name)


    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        for i in self.grades:
            self.average_rating += sum(self.grades[i]) / len(self.grades[i])
        return (f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания:{self.average_rating}\n'
            f'Курсы в процессе изучения: {self.courses_in_progress}\n'
            f'Завершенные курсы: {self.finished_courses}')


class  Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.average_rating = float()
        self.grades = {}

    def __str__(self):
        for i in self.grades:
            self.average_rating += sum(self.grades[i]) / len(self.grades[i])
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.average_rating}')


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress :
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]

        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']


print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка
print(lecturer.grades)  # {'Python': [7]}

lecturer_1 = Lecturer('Сергей', 'Сергеев')
lecturer_1.courses_attached += ['Python']
lecturer_2 = Lecturer('Петр', 'Петров')
lecturer_2.courses_attached += ['Java']

reviewer_1 = Reviewer('Николай', 'Николаев')
reviewer_1.courses_attached += ['Python']
reviewer_1.courses_attached += ['java']

reviewer_2 = Reviewer('Степан', 'Степанов')
reviewer_2.courses_attached += ['Python']
reviewer_2.courses_attached += ['Java']

student_1 = Student('Денис', 'Денисов','М')
student_1.courses_in_progress += ['Python']
student_1.finished_courses += ['Введение в программирование']

student_2 = Student('Екатерина', 'Филатова','Ж')
student_2.courses_in_progress += ['Java']
student_2.finished_courses += ['Введение в программирование']

student_3 = Student('Алексей', 'Смирнов','М')
student_3.courses_in_progress += ['Python']
student_3.finished_courses += ['Введение в программирование']

student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_1, 'Python', 8)
student_1.rate_lecture(lecturer_1, 'Python', 9)

student_2.rate_lecture(lecturer_2, 'Java', 10)
student_2.rate_lecture(lecturer_2, 'Java', 8)
student_2.rate_lecture(lecturer_2, 'Java', 9)

reviewer_1.rate_hw(student_1, 'Python', 8)
reviewer_1.rate_hw(student_1, 'Python', 9)
reviewer_1.rate_hw(student_1, 'Python', 10)

reviewer_2.rate_hw(student_2, 'Java', 8)
reviewer_2.rate_hw(student_2, 'Java', 7)
reviewer_2.rate_hw(student_2, 'Java', 9)

reviewer_2.rate_hw(student_3, 'Python', 9)
reviewer_2.rate_hw(student_3, 'Python', 7)
reviewer_2.rate_hw(student_3, 'Python', 9)
reviewer_2.rate_hw(student_3, 'Python', 7)
reviewer_2.rate_hw(student_3, 'Python', 9)

print('---------------------------------')
print(reviewer_1)
print()
print(reviewer_2)
print('---------------------------------')
print(lecturer_1)
print()
print(lecturer_2)
print('---------------------------------')
print(student_1)
print()
print(student_2)
print()
print(student_3)
print('---------------------------------')

print(f'Результат сравнения студентов (по средним оценкам за ДЗ): \n'
      f'{student_1.name} {student_1.surname} < {student_2.name} {student_2.surname} = {student_1.average_rating > student_2.average_rating}\n'
      f'{student_1.name} {student_1.surname} < {student_3.name} {student_3.surname} = {student_1.average_rating > student_3.average_rating}\n'
      f'{student_2.name} {student_2.surname} < {student_3.name} {student_3.surname} = {student_1.average_rating > student_3.average_rating}')
print('---------------------------------')
print(f'Результат сравнения лекторов (по средним оценкам за лекции): \n'
      f'{lecturer_1.name} {lecturer_1.surname} < {lecturer_2.name} {lecturer_2.surname} = {lecturer_1.average_rating > lecturer_2.average_rating}')
print('---------------------------------')

students_list = [student_1, student_2, student_3]

def students_rating(students_list, course_name):
    sum_all = 0
    count = 0
    for student in students_list:
        if student.courses_in_progress == [course_name]:
            sum_all += student.average_rating
            count += 1
    average_for_all = sum_all / count
    return average_for_all

print(f"Средняя оценка для всех студентов по курсу {'Python'}: {students_rating(students_list, 'Python')}")
print(f"Средняя оценка для всех студентов по курсу {'Java'}: {students_rating(students_list, 'Java')}")
print('---------------------------------')

lecturer_list = [lecturer_1, lecturer_2]
def lectures_rating(lecturer_list, course_name):
    sum_all = 0
    count = 0
    for lecture in lecturer_list:
        if lecture.courses_attached == [course_name]:
            sum_all += lecture.average_rating
            count += 1
    average_for_all = sum_all / count
    return average_for_all
print(f"Средняя оценка для всех лекторов по курсу {'Python'}: {lectures_rating(lecturer_list, 'Python')}")
print('---------------------------------')
