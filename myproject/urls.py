from django.contrib import admin
from django.urls import path, include
from students import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('', include('students.urls')),
    path('api-auth/', include('rest_framework.urls')),
]