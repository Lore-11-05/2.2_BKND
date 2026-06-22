from rest_framework import serializers
from .models import Student, Course, Enrollment

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'nombre', 'correo', 'fecha_inscripcion']

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'nombre', 'creditos', 'profesor']

class EnrollmentSerializer(serializers.ModelSerializer):
    estudiante_nombre = serializers.CharField(source='estudiante.nombre', read_only=True)
    curso_nombre = serializers.CharField(source='curso.nombre', read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'estudiante', 'curso', 'fecha_inscripcion', 'calificacion_final', 'estudiante_nombre', 'curso_nombre']

class StudentWithCoursesSerializer(serializers.ModelSerializer):
    cursos = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'nombre', 'correo', 'fecha_inscripcion', 'cursos']

    def get_cursos(self, obj):
        return [inscripcion.curso.nombre for inscripcion in obj.inscripciones.all()]

class CourseWithStudentsSerializer(serializers.ModelSerializer):
    estudiantes = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ['id', 'nombre', 'creditos', 'profesor', 'estudiantes']

    def get_estudiantes(self, obj):
        return [inscripcion.estudiante.nombre for inscripcion in obj.inscripciones.all()]