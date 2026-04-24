from sqlalchemy import create_engine, func, desc
from sqlalchemy.orm import sessionmaker
from models import Student, Group, Teacher, Subject, Grade

engine = create_engine("postgresql+psycopg://postgres:1234@127.0.0.1:5433/postgres")
Session = sessionmaker(bind=engine)
session = Session()


def select_1():
    return session.query(Student.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))\
        .join(Grade)\
        .group_by(Student.id)\
        .order_by(desc("avg_grade"))\
        .limit(5)\
        .all()


def select_2(subject_id=1):
    return session.query(Student.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))\
        .join(Grade)\
        .filter(Grade.subject_id == subject_id)\
        .group_by(Student.id)\
        .order_by(desc("avg_grade"))\
        .limit(1)\
        .all()


def select_3(subject_id=1):
    return session.query(
        Group.name,
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    )\
    .select_from(Group)\
    .join(Student, Student.group_id == Group.id)\
    .join(Grade, Grade.student_id == Student.id)\
    .filter(Grade.subject_id == subject_id)\
    .group_by(Group.id)\
    .all()

def select_4():
    return session.query(func.round(func.avg(Grade.grade), 2).label("avg_grade")).all()


def select_5(teacher_id=1):
    return session.query(Subject.name)\
        .filter(Subject.teacher_id == teacher_id)\
        .all()


def select_6(group_id=1):
    return session.query(Student.name)\
        .filter(Student.group_id == group_id)\
        .all()


def select_7(group_id=1, subject_id=1):
    return session.query(Student.name, Grade.grade, Grade.date_of)\
        .join(Grade)\
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)\
        .all()


def select_8(teacher_id=1):
    return session.query(func.round(func.avg(Grade.grade), 2).label("avg_grade"))\
        .join(Subject)\
        .filter(Subject.teacher_id == teacher_id)\
        .all()


def select_9(student_id=1):
    return session.query(Subject.name)\
        .join(Grade)\
        .filter(Grade.student_id == student_id)\
        .group_by(Subject.id)\
        .all()


def select_10(student_id=1, teacher_id=1):
    return session.query(Subject.name)\
        .join(Grade)\
        .filter(
            Grade.student_id == student_id,
            Subject.teacher_id == teacher_id
        )\
        .group_by(Subject.id)\
        .all()


if __name__ == "__main__":
    print("select_1:", select_1())
    print("select_2:", select_2())
    print("select_3:", select_3())
    print("select_4:", select_4())
    print("select_5:", select_5())
    print("select_6:", select_6())
    print("select_7:", select_7())
    print("select_8:", select_8())
    print("select_9:", select_9())
    print("select_10:", select_10())