
from django.test import TestCase
from django.contrib.auth.models import User

from rest_framework.test import APITestCase
from rest_framework import status

from django.urls import reverse
from .models import Student, Teacher, Course


class StudentAPITest(APITestCase):

    def setUp(self):
        self.teacher = Teacher.objects.create(
            name="Test Teacher"
        )

        self.course = Course.objects.create(
            name="Python"
        )

        self.student = Student.objects.create(
            name="Test Student",
            age=22,
            teacher=self.teacher
        )

        self.student.courses.add(self.course)

        # Create an admin test user
        self.user = User.objects.create_user(
            username="testadmin",
            password="testpassword",
            is_staff=True
        )

        # Authenticate the test client
        self.client.force_authenticate(user=self.user)

    def test_get_students(self):
        response = self.client.get(
            reverse('student_api')
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_create_student(self):
        data = {
             "name": "New Student",
             "age": 25,
             "teacher": self.teacher.id,
             "courses": [self.course.id]
         }

        response = self.client.post(
            reverse('student_api'),
            data,
            format='json'
        )

        self.assertEqual(
        response.status_code,
        status.HTTP_201_CREATED
        )  

    def test_create_student_invalid_age(self):
        data = {
            "name": "Invalid Student",
            "age": -5,
             "teacher": self.teacher.id,
            "courses": [self.course.id]
         }

        response = self.client.post(
            reverse('student_api'),
            data,
            format='json'
         )

        self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST
         )

    def test_update_student(self):
          data = {
          "name": "Updated Rahul"
         }

          response = self.client.patch(
               reverse('student_detail_api', args=[self.student.id]),
              data,
             format='json'
         )

          self.assertEqual(
          response.status_code,
          status.HTTP_200_OK
         )

    def test_delete_student(self):
          response = self.client.delete(
          reverse('student_delete_api', args=[self.student.id])
         )

          self.assertEqual(
         response.status_code,
         status.HTTP_200_OK
         )

          self.assertFalse(
         Student.objects.filter(id=self.student.id).exists()
         )

    def test_create_student_invalid_teacher(self):
         data = {
         "name": "Test Invalid Teacher",
        "age": 22,
        "teacher": 9999,
        "courses": [self.course.id]
         }

         response = self.client.post(
         reverse('student_api'),
         data,
         format='json'
         )

         self.assertEqual(
         response.status_code,
         status.HTTP_400_BAD_REQUEST
         )
    def test_unauthenticated_access(self):
         self.client.force_authenticate(user=None)

         response = self.client.get(
        reverse('student_api')
          )

         self.assertEqual(
          response.status_code,
          status.HTTP_401_UNAUTHORIZED
         )