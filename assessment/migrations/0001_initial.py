from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Student',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('staff', models.CharField(max_length=200)),
                ('course', models.CharField(max_length=200)),
                ('time_slot', models.CharField(max_length=100)),
                ('domain', models.CharField(choices=[
                    ('Python', 'Python'), ('Python + Web Design', 'Python + Web Design'),
                    ('Python Full Stack', 'Python Full Stack'), ('Web Design', 'Web Design'),
                    ('Core Java', 'Core Java'), ('Core Java + Advanced Java', 'Core Java + Advanced Java'),
                    ('Java Full Stack', 'Java Full Stack'), ('Web Design + React', 'Web Design + React'),
                    ('MERN', 'MERN'), ('Python + MySQL', 'Python + MySQL'),
                    ('Python + Excel', 'Python + Excel'), ('Excel + SQL', 'Excel + SQL'),
                    ('Power BI', 'Power BI'), ('Excel + SQL + Power BI', 'Excel + SQL + Power BI'),
                    ('UI/UX', 'UI/UX'), ('Digital Marketing', 'Digital Marketing'),
                    ('Data Science', 'Data Science'), ('Python + Data Science', 'Python + Data Science'),
                    ('AI', 'AI'), ('Python + DS + ML', 'Python + DS + ML'),
                ], max_length=100)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name='Submission',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('answers', models.JSONField()),
                ('submitted_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('student', models.OneToOneField(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='submission',
                    to='assessment.student'
                )),
            ],
        ),
    ]
