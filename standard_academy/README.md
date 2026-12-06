# Standard Academy School Portal

A Django school portal with separate Student, Teacher and Administrator logins.

## Features
- Public home page branded **Standard Academy** with a five-slide responsive student/classroom photo carousel, automatic 5-second transitions, previous/next controls, slide indicators and three role-specific login links. Carousel photos are loaded from Unsplash, so an internet connection is needed to display them.
- Student portal: view published results, class timetable, exam timetable, school events and attendance history.
- Teacher portal: see only subjects/classes assigned by the administrator; view class result sheets, post/update marks and take class attendance.
- Administrator portal: manage students, teacher profiles, subject assignments, scores, attendance, class timetables, exam timetables and events through Django Admin.
- Role checks restrict each portal and teacher actions to their own assignments.

## Setup (macOS/Linux zsh)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations school
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 8000
```
Open http://127.0.0.1:8000.

## Demo logins
| Role | Username | Password |
|---|---|---|
| Student | `student01` | `Student123!` |
| Teacher | `teacher01` | `Teacher123!` |
| Admin | `schooladmin` | `Admin123!` |

Change these passwords before using the project beyond local demonstration.

## Administrator workflow
1. Sign in using the Admin Login on the home page.
2. Open **School Administration**.
3. Use Django Admin to create Student and Teacher records and matching Django users.
4. Add the user to the `Student` or `Teacher` group. Student accounts must be linked to a Student record; teacher accounts must be linked to a Teacher record.
5. Create Subject Assignments to give each teacher access to their subject/class.
6. Add Timetable Entries, Exam Timetable entries and School Events.
7. Student results entered by assigned teachers appear in the linked student's portal.

Django Admin is available at `/django-admin/`. The standard Django user and group screens are available there too.

## Notes
- This is an educational starter project using SQLite and Django's development server. It is not production-hardened.
- Before deployment, set a secure environment-based `SECRET_KEY`, `DEBUG=False`, configure `ALLOWED_HOSTS`, use HTTPS, configure backups, and add stronger password policies and audit procedures.
- Sample data uses fictional names and demo passwords.
