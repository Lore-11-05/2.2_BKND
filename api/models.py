from django.db import models
from django.core.exceptions import ValidationError

class Student(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    fecha_inscripcion = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre

class Course(models.Model):
    nombre = models.CharField(max_length=100)
    creditos = models.IntegerField()
    profesor = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Enrollment(models.Model):
    estudiante = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='inscripciones')
    curso = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='inscripciones')
    fecha_inscripcion = models.DateField(auto_now_add=True)
    calificacion_final = models.FloatField(null=True, blank=True)

    class Meta:
        unique_together = ['estudiante', 'curso']

    def clean(self):
        if self.calificacion_final is not None:
            if self.calificacion_final < 0 or self.calificacion_final > 100:
                raise ValidationError('La calificacion debe estar entre 0 y 100')

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.estudiante.nombre} - {self.curso.nombre}"