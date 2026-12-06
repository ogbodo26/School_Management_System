from datetime import date
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.db import IntegrityError
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .decorators import role_required
from .models import Student, Teacher, SubjectAssignment, Score, Attendance, TimetableEntry, ExamTimetable, SchoolEvent

def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return render(request, "school/home.html")

def role_login(request, role):
    role_titles = {"student": "Student", "teacher": "Teacher", "admin": "Administrator"}
    if role not in role_titles:
        return redirect("home")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        allowed = bool(user and (user.is_superuser if role == "admin" else user.groups.filter(name=role_titles[role]).exists()))
        if allowed:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Login failed. Check your details and account role.")
    return render(request, "school/login.html", {"role": role, "role_title": role_titles[role]})

@login_required
def dashboard(request):
    user = request.user
    if user.is_superuser or user.groups.filter(name="Administrator").exists():
        return redirect("admin_dashboard")
    if user.groups.filter(name="Teacher").exists():
        return redirect("teacher_dashboard")
    if user.groups.filter(name="Student").exists():
        return redirect("student_dashboard")
    messages.error(request, "This account has no school role assigned. Contact the administrator.")
    logout(request)
    return redirect("home")

@login_required
@role_required("Student")
def student_dashboard(request):
    student = get_object_or_404(Student, user=request.user)
    scores = student.scores.all().order_by("session", "term", "subject")
    return render(request, "school/student_dashboard.html", {
        "student": student, "scores": scores,
        "timetable": TimetableEntry.objects.filter(class_name=student.class_name),
        "exams": ExamTimetable.objects.filter(class_name=student.class_name),
        "events": SchoolEvent.objects.all(),
        "attendance": student.attendance.all()[:15],
    })

@login_required
@role_required("Teacher")
def teacher_dashboard(request):
    teacher = get_object_or_404(Teacher, user=request.user)
    assignments = teacher.assignments.all()
    return render(request, "school/teacher_dashboard.html", {
        "teacher": teacher, "assignments": assignments,
        "students": Student.objects.filter(class_name__in=assignments.values_list("class_name", flat=True)).order_by("class_name", "last_name"),
    })

@login_required
@role_required("Teacher")
def class_results(request, assignment_id):
    teacher = get_object_or_404(Teacher, user=request.user)
    assignment = get_object_or_404(SubjectAssignment, pk=assignment_id, teacher=teacher)
    students = Student.objects.filter(class_name=assignment.class_name).order_by("last_name", "first_name")
    return render(request, "school/class_results.html", {"assignment": assignment, "students": students,
        "scores": Score.objects.filter(student__class_name=assignment.class_name, subject=assignment.subject)})

@login_required
@role_required("Teacher")
@require_POST
def post_result(request, assignment_id):
    teacher = get_object_or_404(Teacher, user=request.user)
    assignment = get_object_or_404(SubjectAssignment, pk=assignment_id, teacher=teacher)
    student = get_object_or_404(Student, pk=request.POST.get("student_id"), class_name=assignment.class_name)
    try:
        value = int(request.POST.get("score", ""))
        if not 0 <= value <= 100:
            raise ValueError
        Score.objects.update_or_create(
            student=student, subject=assignment.subject,
            term=request.POST.get("term", "First Term"),
            session=request.POST.get("session", "2026/2027"),
            defaults={"score": value, "entered_by": request.user},
        )
        messages.success(request, "Result saved.")
    except (ValueError, IntegrityError):
        messages.error(request, "Enter a valid score between 0 and 100.")
    return redirect("class_results", assignment_id=assignment.id)

@login_required
@role_required("Teacher")
def take_attendance(request, assignment_id):
    teacher = get_object_or_404(Teacher, user=request.user)
    assignment = get_object_or_404(SubjectAssignment, pk=assignment_id, teacher=teacher)
    students = Student.objects.filter(class_name=assignment.class_name).order_by("last_name", "first_name")
    if request.method == "POST":
        day = request.POST.get("day")
        try:
            for student in students:
                present = request.POST.get(f"student_{student.id}") == "present"
                Attendance.objects.update_or_create(student=student, day=day, defaults={"present": present, "marked_by": request.user})
            messages.success(request, "Attendance saved for the class.")
            return redirect("teacher_dashboard")
        except (ValueError, TypeError):
            messages.error(request, "Please choose a valid date.")
    return render(request, "school/attendance.html", {"assignment": assignment, "students": students, "today": date.today().isoformat()})

@login_required
@role_required("Administrator")
def admin_dashboard(request):
    return render(request, "school/admin_dashboard.html", {
        "student_count": Student.objects.count(), "teacher_count": Teacher.objects.count(),
        "assignment_count": SubjectAssignment.objects.count(),
        "recent_events": SchoolEvent.objects.all()[:5],
    })

@login_required
@role_required("Administrator")
def setup_accounts(request):
    return redirect("/django-admin/auth/user/")

@login_required
def sign_out(request):
    logout(request)
    return redirect("home")
