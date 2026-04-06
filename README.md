# Student Assessment Portal — Django App

A full-featured Django web application for conducting student assessments with 20 domains, dynamic question banks, and Excel export.

---

## Features

- **20 Domains** with tailored question banks
- **17 Questions per domain**: 10 MCQ + 5 Reasoning + 2 Coding
- **Shuffled questions & MCQ options** on every session
- **Session-based progress saving** (survives page refresh)
- **Excel export**: auto-appends submissions to `submissions_export.xlsx`
- **SQLite database** for all submission storage
- **Clean, responsive UI** with progress tracking sidebar
- **Submission history** viewer at `/submissions/`

---

## Setup Instructions

### 1. Create and activate a virtual environment

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run database migrations

```bash
python manage.py migrate
```

### 4. (Optional) Create a superuser for Django Admin

```bash
python manage.py createsuperuser
```

### 5. Run the development server

```bash
python manage.py runserver
```

### 6. Open the app

- **Student Form**: http://127.0.0.1:8000/
- **Submissions List**: http://127.0.0.1:8000/submissions/
- **Django Admin**: http://127.0.0.1:8000/admin/

---

## Project Structure

```
assessment_project/
├── manage.py
├── requirements.txt
├── submissions_export.xlsx        ← auto-created on first submission
├── db.sqlite3                     ← auto-created after migrate
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── assessment/
    ├── models.py          ← Student, Submission models
    ├── views.py           ← Form, Questions, Submit, Admin views
    ├── urls.py            ← URL routing
    ├── questions.py       ← Full question bank (all 20 domains)
    ├── admin.py           ← Django admin config
    ├── apps.py
    └── templates/
        └── assessment/
            ├── base.html              ← Shared layout & design system
            ├── student_form.html      ← Step 1: Student info form
            ├── questions.html         ← Step 2: Dynamic assessment
            ├── success.html           ← Step 3: Confirmation page
            └── admin_submissions.html ← Submissions overview
```

---

## Excel Export

Each submission is exported to `submissions_export.xlsx` in the project root with columns:

| Name | Staff | Course | Time Slot | Domain | Answers | Submission Time |

- If the file exists → new row is **appended**
- If the file doesn't exist → it is **created automatically**

---

## Available Domains

| Domain | Questions |
|--------|-----------|
| Python | 10 MCQ + 5 Reasoning + 2 Coding |
| Python + Web Design | 10 MCQ + 5 Reasoning + 2 Coding |
| Python Full Stack | 10 MCQ + 5 Reasoning + 2 Coding |
| Web Design | 10 MCQ + 5 Reasoning + 2 Coding |
| Core Java | 10 MCQ + 5 Reasoning + 2 Coding |
| Core Java + Advanced Java | 10 MCQ + 5 Reasoning + 2 Coding |
| Java Full Stack | 10 MCQ + 5 Reasoning + 2 Coding |
| Web Design + React | 10 MCQ + 5 Reasoning + 2 Coding |
| MERN | 10 MCQ + 5 Reasoning + 2 Coding |
| Python + MySQL | 10 MCQ + 5 Reasoning + 2 Coding |
| Python + Excel | 10 MCQ + 5 Reasoning + 2 Coding |
| Excel + SQL | 10 MCQ + 5 Reasoning + 2 Coding |
| Power BI | 10 MCQ + 5 Reasoning + 2 Coding |
| Excel + SQL + Power BI | 10 MCQ + 5 Reasoning + 2 Coding |
| UI/UX | 10 MCQ + 5 Reasoning + 2 Coding |
| Digital Marketing | 10 MCQ + 5 Reasoning + 2 Coding |
| Data Science | 10 MCQ + 5 Reasoning + 2 Coding |
| Python + Data Science | 10 MCQ + 5 Reasoning + 2 Coding |
| AI | 10 MCQ + 5 Reasoning + 2 Coding |
| Python + DS + ML | 10 MCQ + 5 Reasoning + 2 Coding |

---

## Production Notes

Before deploying to production:

1. Change `SECRET_KEY` in `settings.py` to a strong random value
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS` with your domain
4. Use PostgreSQL instead of SQLite for production
5. Set up proper static file serving (WhiteNoise or nginx)
6. Use environment variables for sensitive settings

---

## License

MIT License — Free to use and modify for educational purposes.
