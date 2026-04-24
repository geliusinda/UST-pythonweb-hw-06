from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Student, Group, Teacher, Subject, Grade
from faker import Faker
import random
from datetime import datetime

engine = create_engine("postgresql+psycopg://postgres:1234@127.0.0.1:5433/postgres")
Session = sessionmaker(bind=engine)
session = Session()

fake = Faker()

groups = [Group(name=f"Group {i}") for i in range(1, 4)]
session.add_all(groups)
session.commit()

teachers = [Teacher(name=fake.name()) for _ in range(5)]
session.add_all(teachers)
session.commit()

subjects = []
for _ in range(6):
    subject = Subject(
        name=fake.word(),
        teacher_id=random.choice(teachers).id
    )
    subjects.append(subject)

session.add_all(subjects)
session.commit()

students = []
for _ in range(40):
    student = Student(
        name=fake.name(),
        group_id=random.choice(groups).id
    )
    students.append(student)

session.add_all(students)
session.commit()

# оценки
for student in students:
    for subject in subjects:
        for _ in range(random.randint(5, 10)):
            grade = Grade(
                grade=random.randint(60, 100),
                student_id=student.id,
                subject_id=subject.id,
                date_of=datetime.now()
            )
            session.add(grade)

session.commit()

print("DONE")