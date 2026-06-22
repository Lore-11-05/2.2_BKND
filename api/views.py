from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Avg
from .models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer, CourseSerializer, EnrollmentSerializer,
    StudentWithCoursesSerializer, CourseWithStudentsSerializer
)

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    @action(detail=True, methods=['get'])
    def cursos(self, request, pk=None):
        estudiante = self.get_object()
        serializer = StudentWithCoursesSerializer(estudiante)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def promedio_mayor_90(self, request):
        estudiantes = Student.objects.annotate(
            promedio=Avg('inscripciones__calificacion_final')
        ).filter(promedio__gt=90)
        serializer = StudentSerializer(estudiantes, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def buscar(self, request):
        nombre = request.query_params.get('nombre', '')
        if nombre:
            estudiantes = Student.objects.filter(nombre__icontains=nombre)
            serializer = StudentSerializer(estudiantes, many=True)
            return Response(serializer.data)
        return Response({'error': 'Parametro nombre requerido'}, status=400)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    @action(detail=True, methods=['get'])
    def estudiantes(self, request, pk=None):
        curso = self.get_object()
        serializer = CourseWithStudentsSerializer(curso)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def mas_de_5_estudiantes(self, request):
        cursos = Course.objects.annotate(
            num_estudiantes=Count('inscripciones')
        ).filter(num_estudiantes__gt=5)
        serializer = CourseSerializer(cursos, many=True)
        return Response(serializer.data)

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer