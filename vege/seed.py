from faker import Faker
import random
from .models import *
from django.db.models import Sum
from django.utils import timezone


def create_subject_marks(n):
    try:
        student_objs = Student.objects.all()
        for student in student_objs:
            subjects = Subject.objects.all()
            for subject in subjects:
                SubjectMarks.objects.create(
                    subject = subject,
                    student = student,
                    marks = random.randint(0,100)
                )
    except Exception as e:
        print(e)


fake = Faker()
def seed_db(n)-> None:
    try:
        for i in range(0,n):
            department_objs = Department.objects.all()
            random_index = random.randint(0,len(department_objs)-1)
            department = department_objs[random_index]
            student_id = f'STU-0{random.randint(100,999)}'
            student_name = fake.name()
            student_email = fake.email()
            student_age = random.randint(20,30)
            student_address = fake.address()


            student_id_obj = StudentID.objects.create(student_id = student_id)

            student_obj = Student.objects.create(
                department = department,
                student_name = student_name,
                student_email = student_email,
                student_id = student_id_obj,
                student_address = student_address,
                student_age = student_age,
            )

    except Exception as e:
        print(e)



def generate_report_card():
    ranks = Student.objects.annotate(
        marks=Sum('studentMarks__marks')
    ).order_by('-marks', 'student_age')

    today = timezone.localdate()

    i = 1
    for rank in ranks:
        ReportCard.objects.update_or_create(
            student=rank,
            date_of_report_card_generation=today,
            defaults={
                'student_rank': i
            }
        )
        i += 1
