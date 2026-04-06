from django.db import models
from django.utils import timezone


DOMAIN_CHOICES = [
    ('Python', 'Python'),
    ('Python + Web Design', 'Python + Web Design'),
    ('Python Full Stack', 'Python Full Stack'),
    ('Web Design', 'Web Design'),
    ('Core Java', 'Core Java'),
    ('Core Java + Advanced Java', 'Core Java + Advanced Java'),
    ('Java Full Stack', 'Java Full Stack'),
    ('Web Design + React', 'Web Design + React'),
    ('MERN', 'MERN'),
    ('Python + MySQL', 'Python + MySQL'),
    ('Python + Excel', 'Python + Excel'),
    ('Excel + SQL', 'Excel + SQL'),
    ('Power BI', 'Power BI'),
    ('Excel + SQL + Power BI', 'Excel + SQL + Power BI'),
    ('UI/UX', 'UI/UX'),
    ('Digital Marketing', 'Digital Marketing'),
    ('Data Science', 'Data Science'),
    ('Python + Data Science', 'Python + Data Science'),
    ('AI', 'AI'),
    ('Python + DS + ML', 'Python + DS + ML'),
]


class Student(models.Model):
    name = models.CharField(max_length=200)
    staff = models.CharField(max_length=200)
    course = models.CharField(max_length=200)
    time_slot = models.CharField(max_length=100)
    domain = models.CharField(max_length=100, choices=DOMAIN_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.domain}"


class Submission(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='submission')
    answers = models.JSONField()  # Store all answers as JSON
    submitted_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Submission: {self.student.name} at {self.submitted_at}"
