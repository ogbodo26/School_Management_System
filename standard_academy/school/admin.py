from django.contrib import admin
from .models import Student, Teacher, SubjectAssignment, Score, Attendance, TimetableEntry, ExamTimetable, SchoolEvent

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("admission_number", "first_name", "last_name", "class_name", "user")
    search_fields = ("admission_number", "first_name", "last_name")
    list_filter = ("class_name",)

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("staff_number", "user")

@admin.register(SubjectAssignment)
class SubjectAssignmentAdmin(admin.ModelAdmin):
    list_display = ("teacher", "subject", "class_name")
    list_filter = ("class_name", "subject")

@admin.register(Score)
class ScoreAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "score", "term", "session")
    list_filter = ("class_name",) if False else ("subject", "term", "session")

admin.site.register(Attendance)
admin.site.register(TimetableEntry)
admin.site.register(ExamTimetable)
admin.site.register(SchoolEvent)
admin.site.site_header = "Standard Academy Administration"
