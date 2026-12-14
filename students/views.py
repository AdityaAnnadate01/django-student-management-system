
from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from .forms import StudentForm
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from rest_framework.decorators import api_view, permission_classes
from .permissions import IsAdminOrReadOnly
from rest_framework.response import Response
from .serializers import StudentSerializer
from rest_framework import status

def home(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
           form.save()
           messages.success(request, 'Student added successfully!')
           return redirect('home')

    else:
        form = StudentForm()

    search_query = request.GET.get('search', '')
    if search_query:
          students = Student.objects.filter(
             Q(name__icontains=search_query) |
            Q(courses__name__icontains=search_query)
           ).distinct().order_by('id')
    else:
         students = Student.objects.all().order_by('id')

    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    students = paginator.get_page(page_number)

    return render(request, 'students/home.html', {
        'students': students,
        'form': form
    })

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
          form.save()
          messages.success(request, 'Student updated successfully!')
          return redirect('home')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/edit.html', {
        'form': form,
        'student': student
    })
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
       student.delete()
       messages.success(request, 'Student deleted successfully!')
       return redirect('home')

    return render(request, 'students/delete.html', {
        'student': student
    })

@api_view(['GET', 'POST'])
@permission_classes([IsAdminOrReadOnly])
def student_api(request):

    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAdminOrReadOnly])
def student_detail_api(request, id):

    student = get_object_or_404(Student, id=id)

    serializer = StudentSerializer(
        student,
        data=request.data,
        partial=True,
    )

    if serializer.is_valid():
         serializer.save()
         return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAdminOrReadOnly])
def student_delete_api(request, id):

    student = get_object_or_404(Student, id=id)

    student.delete()

    return Response(
        {"message": "Student deleted successfully!"},
        status=status.HTTP_200_OK
    )