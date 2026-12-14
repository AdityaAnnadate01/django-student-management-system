from rest_framework import serializers
from .models import Student, Teacher, Course

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['id', 'name']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name']

class StudentSerializer(serializers.ModelSerializer):

    teacher = serializers.PrimaryKeyRelatedField(
    queryset=Teacher.objects.all(),
    allow_null=True,
    required=False
    )

    courses = serializers.PrimaryKeyRelatedField(
    queryset=Course.objects.all(),
    many=True,
    required=False
    )
    class Meta:
        model = Student
        fields = '__all__'

    def validate_age(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Age must be greater than zero."
            )

        return value