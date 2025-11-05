from classes.exercise2.student import Student


class GradeCalculator:
    @staticmethod
    def average_grade(student: Student):
        return sum(student.grades) / len(student.grades)
