from django.core.management.base import BaseCommand
from api.models import Student, Course, Enrollment
import random

class Command(BaseCommand):
    help = 'Pobla la base de datos con datos de prueba'

    def handle(self, *args, **kwargs):
        nombres = ['Ana Garcia', 'Carlos Lopez', 'Maria Martinez', 'Jose Rodriguez',
                   'Laura Fernandez', 'Miguel Sanchez', 'Carmen Perez', 'Antonio Gomez',
                   'Isabel Jimenez', 'Pablo Ruiz']

        cursos_data = [('Matematicas', 4, 'Dr. Hernandez'), ('Fisica', 3, 'Dra. Vargas'),
                       ('Programacion', 4, 'Dr. Castillo'), ('Quimica', 3, 'Dra. Mora'),
                       ('Historia', 3, 'Dr. Reyes')]

        estudiantes = []
        for nombre in nombres:
            correo = nombre.lower().replace(' ', '.') + '@universidad.edu.mx'
            estudiante = Student.objects.create(nombre=nombre, correo=correo)
            estudiantes.append(estudiante)

        cursos = []
        for nombre, creditos, profesor in cursos_data:
            curso = Course.objects.create(nombre=nombre, creditos=creditos, profesor=profesor)
            cursos.append(curso)

        contador = 0
        for _ in range(20):
            estudiante = random.choice(estudiantes)
            curso = random.choice(cursos)
            calificacion = random.randint(0, 100)
            try:
                Enrollment.objects.create(estudiante=estudiante, curso=curso, calificacion_final=calificacion)
                contador += 1
            except:
                continue

        self.stdout.write(self.style.SUCCESS(f'Datos creados: {len(estudiantes)} estudiantes, {len(cursos)} cursos, {contador} inscripciones'))