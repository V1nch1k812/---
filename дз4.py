class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        
    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'
    
    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        avg = self.average_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'
        return (f"Имя: {self.name}\nФамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        avg = self.average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg}"
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()

class Reviewer(Mentor):
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

def average_student_grade(students_list, course_name):
    total_grades = []
    for student in students_list:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

def average_lecturer_grade(lecturers_list, course_name):
    total_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')

print(isinstance(lecturer, Mentor))
print(isinstance(reviewer, Mentor))
print(lecturer.courses_attached)
print(reviewer.courses_attached)

best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']

student = Student('Алёхина', 'Ольга', 'Ж')
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))
print(student.rate_lecture(lecturer, 'Java', 8))
print(student.rate_lecture(lecturer, 'С++', 8))
print(student.rate_lecture(reviewer, 'Python', 6))

print(lecturer.grades)
print(best_student.grades)

print("\n--- Проверка __str__ ---")
print(lecturer)
print()
print(reviewer)
print()
print(student)

print("\n--- Проверка сравнения лекторов ---")
lecturer2 = Lecturer('Петр', 'Петров')
lecturer2.grades = {'Python': [10, 9, 9]}
print(f"lecturer (среднее {lecturer.average_grade()}) > lecturer2 (среднее {lecturer2.average_grade()})? {lecturer > lecturer2}")
print(f"lecturer < lecturer2? {lecturer < lecturer2}")
print(f"lecturer == lecturer2? {lecturer == lecturer2}")

print("\n--- Проверка сравнения студентов ---")
student2 = Student('Иван', 'Сидоров', 'М')
student2.grades = {'Python': [10, 10, 9]}
print(f"student (среднее {student.average_grade()}) > student2 (среднее {student2.average_grade()})? {student > student2}")

print("\n--- Полевые испытания ---")

reviewer2 = Reviewer('Анна', 'Смирнова')

reviewer.courses_attached += ['Python']
reviewer2.courses_attached += ['Java']

student3 = Student('Мария', 'Петрова', 'Ж')
student3.courses_in_progress += ['Python', 'Java']
student3.grades = {'Python': [8, 9, 10], 'Java': [7, 8]}

student4 = Student('Дмитрий', 'Соколов', 'М')
student4.courses_in_progress += ['Python']
student4.grades = {'Python': [6, 7, 8]}

lecturer3 = Lecturer('Елена', 'Козлова')
lecturer3.courses_attached += ['Python', 'Java']
lecturer3.grades = {'Python': [10, 9, 9], 'Java': [8, 9]}

lecturer4 = Lecturer('Алексей', 'Морозов')
lecturer4.courses_attached += ['Python']
lecturer4.grades = {'Python': [7, 8, 8]}

students_list = [student, student2, student3, student4]
lecturers_list = [lecturer, lecturer2, lecturer3, lecturer4]

print(f"\nСредняя оценка за ДЗ по Python: {average_student_grade(students_list, 'Python')}")
print(f"Средняя оценка за ДЗ по Java: {average_student_grade(students_list, 'Java')}")
print(f"Средняя оценка за лекции по Python: {average_lecturer_grade(lecturers_list, 'Python')}")
print(f"Средняя оценка за лекции по Java: {average_lecturer_grade(lecturers_list, 'Java')}")

print(f"\nСравнение студентов: student > student3? {student > student3}")
print(f"Сравнение лекторов: lecturer < lecturer3? {lecturer < lecturer3}")
print(f"Информация о reviewer2:\n{reviewer2}")