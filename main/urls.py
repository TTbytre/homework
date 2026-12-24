from django.urls import path
from .views import StudentAPIView, TeacherAPIView

urlpatterns = [
    path('students/', StudentAPIView.as_view(), name='students'),
    path('teachers/', TeacherAPIView.as_view(), name='teachers'),
]
