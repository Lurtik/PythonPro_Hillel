import copy
import re
from functools import total_ordering


class ValidationError(ValueError):
    pass


class InvalidNameError(ValidationError):
    pass


class InvalidAgeError(ValidationError):
    pass


class InvalidEmailError(ValidationError):
    pass


class InvalidGradeError(ValidationError):
    pass


class InvalidRateError(ValidationError):
    pass


class ValidatedField:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name
        self.public_name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        setattr(instance, self.private_name, self.validate(value))

    def validate(self, value):
        raise NotImplementedError


class AgeField(ValidatedField):
    def validate(self, value):
        if isinstance(value, bool):
            raise InvalidAgeError("Вік має бути цілим числом")
        try:
            age = int(value)
        except (TypeError, ValueError):
            raise InvalidAgeError(f"Вік має бути цілим числом, отримано: {value!r}")
        if not 0 <= age <= 100:
            raise InvalidAgeError(f"Вік має бути в діапазоні 0-100, отримано: {age}")
        return age


class EmailField(ValidatedField):
    PATTERN = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")

    def validate(self, value):
        if not isinstance(value, str) or not self.PATTERN.match(value):
            raise InvalidEmailError(f"Некоректний email: {value!r}")
        return value


class GradeField(ValidatedField):
    def validate(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InvalidGradeError(f"Середній бал має бути числом, отримано: {value!r}")
        if not 0 <= value <= 100:
            raise InvalidGradeError(
                f"Середній бал має бути в діапазоні 0-100, отримано: {value}"
            )
        return float(value)


class RateField(ValidatedField):
    def validate(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InvalidRateError(f"Ставка має бути числом, отримано: {value!r}")
        if value <= 0:
            raise InvalidRateError(f"Ставка має бути додатною, отримано: {value}")
        return float(value)


class Person:
    age = AgeField()
    email = EmailField()

    def __init__(self, name, surname, age, email):
        self.name = name
        self.surname = surname
        self.age = age
        self.email = email

    @staticmethod
    def _validate_name(value, field):
        if not isinstance(value, str) or not value.strip():
            raise InvalidNameError(f"{field} не може бути порожнім")
        if any(ch.isdigit() or ch.isspace() for ch in value):
            raise InvalidNameError(f"{field} не повинен містити цифр або пробілів: {value!r}")
        return value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = self._validate_name(value, "Ім'я")

    @property
    def surname(self):
        return self._surname

    @surname.setter
    def surname(self, value):
        self._surname = self._validate_name(value, "Прізвище")

    def __str__(self):
        return f"{self.name} {self.surname}, {self.age} р., {self.email}"

    def __repr__(self):
        return (f"{type(self).__name__}(name={self.name!r}, surname={self.surname!r}, "
                f"age={self.age!r}, email={self.email!r})")


@total_ordering
class Student(Person):
    avg_grade = GradeField()

    def __init__(self, name, surname, age, email, group_num, course_list, avg_grade):
        super().__init__(name, surname, age, email)
        self.group_num = group_num
        self.course_list = list(course_list)
        self.avg_grade = avg_grade

    def __str__(self):
        return (f"Студент: {super().__str__()} | група {self.group_num} | "
                f"курси: {', '.join(self.course_list) or '-'} | бал {self.avg_grade:.1f}")

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg_grade == other.avg_grade

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg_grade < other.avg_grade

    __hash__ = None


@total_ordering
class Teacher(Person):
    hourly_rate = RateField()

    def __init__(self, name, surname, age, email, specialization, experience, hourly_rate):
        super().__init__(name, surname, age, email)
        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    @property
    def experience(self):
        return self._experience

    @experience.setter
    def experience(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValidationError(f"Досвід має бути невід'ємним числом, отримано: {value!r}")
        self._experience = value

    def __str__(self):
        return (f"Викладач: {super().__str__()} | {self.specialization} | "
                f"досвід {self.experience} р. | ставка {self.hourly_rate:.2f}/год")

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience == other.experience

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience

    __hash__ = None


class Administrator(Person):
    def __init__(self, name, surname, age, email, position, access_level):
        super().__init__(name, surname, age, email)
        self.position = position
        self.access_level = access_level

    @property
    def access_level(self):
        return self._access_level

    @access_level.setter
    def access_level(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValidationError(f"Рівень доступу має бути цілим числом >= 1, отримано: {value!r}")
        self._access_level = value

    def __str__(self):
        return f"Адміністратор: {super().__str__()} | {self.position} | доступ {self.access_level}"


class Prototype:
    def clone(self):
        return copy.deepcopy(self)


class CourseTemplate(Prototype):
    def __init__(self, title, hours, topics):
        self.title = title
        self.hours = hours
        self.topics = list(topics)

    def __str__(self):
        return f"Курс '{self.title}' ({self.hours} год): {', '.join(self.topics)}"


class StudyGroup(Prototype):
    def __init__(self, number, students, courses):
        self.number = number
        self.students = list(students)
        self.courses = list(courses)

    def __str__(self):
        return (f"Група {self.number}: {len(self.students)} студ., "
                f"{len(self.courses)} курс(ів)")


class CurriculumPlan(Prototype):
    def __init__(self, name, courses):
        self.name = name
        self.courses = list(courses)

    def __str__(self):
        return f"План '{self.name}': {', '.join(c.title for c in self.courses)}"


if __name__ == "__main__":
    try:
        Person("Іван", "Іванов", 200, "ivan@mail.com")
    except InvalidAgeError as e:
        print("Помилка:", e)

    try:
        Person("Іван", "Іванов", 20, "ivanmail.com")
    except InvalidEmailError as e:
        print("Помилка:", e)

    try:
        Student("Іван", "Іванов", 20, "ivan@mail.com", "KN-1", ["Python"], 150)
    except InvalidGradeError as e:
        print("Помилка:", e)

    try:
        Teacher("Ольга", "Коваль", 40, "olga@mail.com", "Python", 10, -100)
    except InvalidRateError as e:
        print("Помилка:", e)

    s1 = Student("Іван", "Іванов", 20, "ivan@mail.com", "KN-1", ["Python"], 85)
    s2 = Student("Марія", "Петренко", 19, "maria@mail.com", "KN-1", ["SQL"], 92)
    print(s1)
    print("s1 < s2:", s1 < s2)

    course = CourseTemplate("Python", 60, ["Основи", "ООП"])
    course_copy = course.clone()
    course_copy.topics.append("Дескриптори")
    print(course)
    print(course_copy)