from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from school.models import Student, Teacher, SubjectAssignment, Score, TimetableEntry, ExamTimetable, SchoolEvent
from datetime import date, time

class Command(BaseCommand):
    help = "Create demo Standard Academy users and sample school data."
    def handle(self, *args, **kwargs):
        for role in ["Student", "Teacher", "Administrator"]:
            Group.objects.get_or_create(name=role)
        def account(username, password, first, last, role):
            user, _ = User.objects.get_or_create(username=username, defaults={"first_name": first, "last_name": last})
            user.first_name, user.last_name = first, last
            user.set_password(password)
            user.save()
            user.groups.add(Group.objects.get(name=role))
            return user
        student_user = account("student01", "Student123!", "Ada", "Okafor", "Student")
        teacher_user = account("teacher01", "Teacher123!", "Tunde", "Bello", "Teacher")
        admin_user, _ = User.objects.get_or_create(username="schooladmin", defaults={"is_staff": True, "is_superuser": True})
        admin_user.is_staff = admin_user.is_superuser = True
        admin_user.set_password("Admin123!")
        admin_user.save()
        student, _ = Student.objects.get_or_create(admission_number="SA-001", defaults={
            "user": student_user, "first_name": "Ada", "last_name": "Okafor", "class_name": "JSS 1", "guardian_phone": "08000000000"})
        if student.user_id is None:
            student.user = student_user
            student.save()
        teacher, _ = Teacher.objects.get_or_create(user=teacher_user, defaults={"staff_number": "STAFF-001"})
        assignment, _ = SubjectAssignment.objects.get_or_create(teacher=teacher, subject="Mathematics", class_name="JSS 1")
        Score.objects.get_or_create(student=student, subject="Mathematics", term="First Term", session="2026/2027", defaults={"score": 86, "entered_by": teacher_user})
        TimetableEntry.objects.get_or_create(class_name="JSS 1", day="Monday", start_time=time(8,0), defaults={"end_time": time(8,40), "subject": "Mathematics", "venue": "Room 1"})
        ExamTimetable.objects.get_or_create(class_name="JSS 1", subject="Mathematics", exam_date=date(2027,2,10), defaults={"start_time": time(9,0), "venue": "Hall A", "instructions": "Come with writing materials."})
        SchoolEvent.objects.get_or_create(title="Inter-house Sports", defaults={"event_date": date(2027,3,5), "details": "Annual school sports day.", "venue": "School Field"})
        self.stdout.write(self.style.SUCCESS("Demo accounts and Standard Academy sample data created."))
