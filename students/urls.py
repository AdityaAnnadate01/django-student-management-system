from django.urls import path
from . import views

urlpatterns = [
    path('api/students/', views.student_api, name='student_api'),
    path('api/students/<int:id>/', views.student_detail_api, name='student_detail_api'),
    path('api/students/<int:id>/delete/', views.student_delete_api, name='student_delete_api'),
]