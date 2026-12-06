from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("login/<str:role>/", views.role_login, name="role_login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("student/", views.student_dashboard, name="student_dashboard"),
    path("teacher/", views.teacher_dashboard, name="teacher_dashboard"),
    path("teacher/assignment/<int:assignment_id>/results/", views.class_results, name="class_results"),
    path("teacher/assignment/<int:assignment_id>/post-result/", views.post_result, name="post_result"),
    path("teacher/assignment/<int:assignment_id>/attendance/", views.take_attendance, name="take_attendance"),
    path("school-admin/", views.admin_dashboard, name="admin_dashboard"),
    path("school-admin/accounts/", views.setup_accounts, name="setup_accounts"),
    path("logout/", views.sign_out, name="logout"),
]
