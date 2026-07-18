from django.urls import path
from .views import home

urlpatterns = [
    path('', home, name='exams_home'),
]
