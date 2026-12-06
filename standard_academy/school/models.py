from django.conf import settings
from django.db import models

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, related_name="student_profile")
    admission_number = models.CharField(max_length=30, unique=True)
    first_name = models.CharField(max_length=60)
    last_name = models.CharField(max_length=60)
    class_name = models.CharField(max_length=40)
    guardian_phone = models.CharField(max_length=25, blank=True)
    def __str__(self):
        return f"{self.admission_number} - {self.first_name} {self.last_name}"

class Teacher(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="teacher_profile")
    staff_number = models.CharField(max_length=30, unique=True)
    def __str__(self):
        return f"{self.staff_number} - {self.user.get_full_name() or self.user.username}"

class SubjectAssignment(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name="assignments")
    subject = models.CharField(max_length=60)
    class_name = models.CharField(max_length=40)
    class Meta:
        unique_together = ("teacher", "subject", "class_name")
    def __str__(self):
        return f"{self.subject} / {self.class_name} ({self.teacher})"

class Score(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="scores")
    subject = models.CharField(max_length=60)
    term = models.CharField(max_length=30, default="First Term")
    session = models.CharField(max_length=20, default="2026/2027")
    score = models.PositiveSmallIntegerField()
    entered_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)
    class Meta:
        unique_together = ("student", "subject", "term", "session")
    def __str__(self):
        return f"{self.student} / {self.subject}: {self.score}"

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance")
    day = models.DateField()
    present = models.BooleanField(default=True)
    marked_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    class Meta:
        unique_together = ("student", "day")
        ordering = ["-day"]

class TimetableEntry(models.Model):
    DAYS = [(d, d) for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]]
    class_name = models.CharField(max_length=40)
    day = models.CharField(max_length=12, choices=DAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    subject = models.CharField(max_length=60)
    venue = models.CharField(max_length=40, blank=True)
    class Meta:
        ordering = ["day", "start_time"]
    def __str__(self):
        return f"{self.class_name} - {self.day} - {self.subject}"

class ExamTimetable(models.Model):
    class_name = models.CharField(max_length=40)
    subject = models.CharField(max_length=60)
    exam_date = models.DateField()
    start_time = models.TimeField()
    venue = models.CharField(max_length=40, blank=True)
    instructions = models.CharField(max_length=240, blank=True)
    class Meta:
        ordering = ["exam_date", "start_time"]

class SchoolEvent(models.Model):
    title = models.CharField(max_length=120)
    event_date = models.DateField()
    details = models.TextField(blank=True)
    venue = models.CharField(max_length=80, blank=True)
    class Meta:
        ordering = ["event_date"]
    def __str__(self):
        return self.title
