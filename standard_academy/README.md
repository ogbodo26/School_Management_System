# 🎓 Standard Academy School Portal

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Django](https://img.shields.io/badge/Django-5.2-green)
![Database](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Status](https://img.shields.io/badge/Status-Development-orange)

A Django-powered school management platform designed to simplify academic administration, student performance tracking, attendance monitoring, and school information management.

The platform provides dedicated dashboards for students, teachers, and administrators, creating a centralized environment for managing essential school activities.

---

## 📌 Project Overview

Standard Academy School Portal is a web-based school management application developed using Python and Django.

The application digitizes essential school operations by providing role-based access to different users.

Teachers can manage student results and attendance, students can access their academic information, and administrators can monitor school activities through a centralized dashboard.

This project demonstrates practical implementation of Django web development, database modelling, authentication, authorization, and dynamic web application development.

## ✨ Key Features

### 1. Student Management
- Student profile management.
- Unique admission numbers.
- Student class identification.
- Guardian contact information.
- Individual student dashboards.

### 2. Teacher Management
- Teacher profiles and staff identification numbers.
- Subject and class assignments.
- Teacher-specific dashboards.
- Access to assigned classes and students.

### 3. Academic Results Management
- Teachers can enter student scores.
- Update previously entered results.
- Results organized by subject, term, and academic session.
- Students can access their academic results.

### 4. Attendance Management
- Daily student attendance recording.
- Present and absent status tracking.
- Attendance records linked to individual students.
- Teachers can manage attendance for their assigned classes.

### 5. Timetable Management
- Class timetable management.
- Examination timetable management.
- Scheduled subjects, dates, and times.
- Examination venues and instructions.

### 6. Student Dashboard

Students can access:
- Personal academic information.
- Examination results.
- Attendance records.
- Class timetables.
- Examination schedules.
- School events and announcements.

### 7. Administrator Dashboard
- Total student count.
- Total teacher count.
- Subject assignment statistics.
- Recent school events.
- Administrative account management through Django Admin.

### 8. Authentication and Authorization
- Student login.
- Teacher login.
- Administrator login.
- Role-based dashboard redirection.
- Protected dashboard routes.
- Restricted access to teacher and administrator operations.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django 5.2 | Web application framework |
| SQLite | Database |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| JavaScript | Frontend interactions |
| Git | Version control |
| GitHub | Source code hosting |

---

## 📂 Project Structure

```text
standard_academy/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── school/
│   ├── management/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── decorators.py
│   └── apps.py
│
├── templates/
│   ├── base.html
│   └── school/
│       ├── home.html
│       ├── login.html
│       ├── student_dashboard.html
│       ├── teacher_dashboard.html
│       ├── admin_dashboard.html
│       ├── attendance.html
│       └── class_results.html
│
├── requirements.txt
├── manage.py
├── db.sqlite3
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these instructions to run the application locally.

### Prerequisites

Ensure you have installed:

- Python 3.10 or later.
- pip (Python package manager).
- Git.

### 1. Clone the Repository

```bash
git clone https://github.com/ogbodo26/standard-academy-school-portal.git
```

### 2. Navigate into the Project

```bash
cd standard-academy-school-portal/standard_academy
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Linux/macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your administrator credentials.

### 8. Start the Development Server

```bash
python manage.py runserver 8000
```

### 9. Access the Application

**School Portal**

http://127.0.0.1:8000/

**Django Administration**

http://127.0.0.1:8000/django-admin/

---

## 🔐 User Roles

The application supports three primary user roles.

| Role | Responsibilities |
|---|---|
| Administrator | School administration and management dashboard |
| Teacher | Assigned classes, academic results and attendance |
| Student | Academic results, attendance and school schedules |

Access to dashboards and operations is controlled through authentication and role-based authorization.

---

## 🗄️ Database Models

The application uses Django ORM to manage its database.

Core models include:

| Model | Description |
|---|---|
| Student | Stores student information and admission details |
| Teacher | Stores teacher information and staff details |
| SubjectAssignment | Connects teachers to subjects and classes |
| Score | Stores students' academic results |
| Attendance | Stores daily attendance records |
| TimetableEntry | Stores regular class timetables |
| ExamTimetable | Stores examination schedules |
| SchoolEvent | Stores school events and announcements |

---

## 🌐 Application Routes

| Route | Description |
|---|---|
| `/` | School homepage |
| `/login/student/` | Student login |
| `/login/teacher/` | Teacher login |
| `/login/admin/` | Administrator login |
| `/dashboard/` | Role-based dashboard redirection |
| `/student/` | Student dashboard |
| `/teacher/` | Teacher dashboard |
| `/school-admin/` | Administrator dashboard |
| `/logout/` | Logout |
| `/django-admin/` | Django administration |

---

## 📸 Application Screenshots

Screenshots will be added to showcase the application's interface.

Recommended screenshots:

1. School homepage.
2. Login interface.
3. Administrator dashboard.
4. Teacher dashboard.
5. Student dashboard.
6. Attendance management page.
7. Academic results page.

Store screenshots inside:

```text
docs/screenshots/
```

Example:

```markdown
![Student Dashboard](docs/screenshots/student-dashboard.png)
```

---

## 🚀 Future Improvements

Potential enhancements include:

- Automated report card generation.
- Student fee and payment management.
- Parent/guardian portal.
- Automated examination result calculations.
- Email and SMS notifications.
- Advanced analytics and reporting.
- Improved mobile responsiveness.
- Online assignment management.
- Production deployment.

---

## 🎯 Project Objectives

This project demonstrates practical skills in:

- Python programming.
- Django web development.
- Database design and management.
- Model-View-Template (MVT) architecture.
- User authentication and authorization.
- CRUD operations.
- Backend application development.
- Git and GitHub version control.

---

## 🔒 Security Considerations

Before deploying this application to production:

- Store Django secret keys in environment variables.
- Set `DEBUG = False`.
- Configure `ALLOWED_HOSTS`.
- Use HTTPS.
- Protect sensitive student information.
- Never upload passwords or private credentials to GitHub.
- Avoid committing databases containing real student records.
- Configure production database backups.
- Review authentication and authorization permissions.

---

## 👨‍💻 Author

**Fredrick**

Python Developer | Django Developer

- GitHub: [@ogbodo26](https://github.com/ogbodo26)
- GitHub Profile: https://github.com/ogbodo26

---

## 📄 License

No license has currently been specified for this project. Add an appropriate LICENSE file if you intend to distribute or allow reuse of the source code.