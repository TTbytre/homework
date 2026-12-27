from django.urls import path
from .views import (
    StudentAPIView,
    StudentDetailAPIView,
    TeacherAPIView,
    TeacherDetailAPIView,
)

urlpatterns = [
    path('students/', StudentAPIView.as_view(), name='students'),
    path('students/<int:pk>/', StudentDetailAPIView.as_view(), name='student-detail'),
    path('teachers/', TeacherAPIView.as_view(), name='teachers'),
    path('teachers/<int:pk>/', TeacherDetailAPIView.as_view(), name='teacher-detail'),
]
