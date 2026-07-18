from django.http import HttpResponse


def home(request):
    return HttpResponse("Dashboard app")


def super_admin_dashboard(request):
    return HttpResponse("Super Admin Dashboard")


def admin_dashboard(request):
    return HttpResponse("Admin Dashboard")


def teacher_dashboard(request):
    return HttpResponse("Teacher Dashboard")


def student_dashboard(request):
    return HttpResponse("Student Dashboard")


def observer_dashboard(request):
    return HttpResponse("Observer Dashboard")
