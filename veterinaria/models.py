from django.db import models
from django.contrib.auth.models import AbstractUser


class Usuario(AbstractUser):
    es_veterinario = models.BooleanField(default=False)
    telefono = models.CharField(max_length=20, blank=True)
    foto = models.ImageField(upload_to='usuarios/', blank=True, null=True)

    def __str__(self):
        return self.get_full_name() or self.username


class Especialidad(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name_plural = 'Especialidades'


class Veterinario(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='veterinario')
    especialidad = models.ForeignKey(Especialidad, on_delete=models.SET_NULL, null=True)
    matricula = models.CharField(max_length=50, unique=True)
    foto = models.ImageField(upload_to='veterinarios/', blank=True, null=True)

    def __str__(self):
        return f'Dr/a. {self.usuario.get_full_name()}'


class Duenio(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='duenio')
    dni = models.CharField(max_length=10, unique=True)
    direccion = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f'{self.usuario.get_full_name()} (DNI: {self.dni})'

    class Meta:
        verbose_name = 'Dueño'
        verbose_name_plural = 'Dueños'


class Mascota(models.Model):
    ESPECIES = [
        ('perro', 'Perro'),
        ('gato', 'Gato'),
        ('ave', 'Ave'),
        ('conejo', 'Conejo'),
        ('otro', 'Otro'),
    ]
    duenio = models.ForeignKey(Duenio, on_delete=models.CASCADE, related_name='mascotas')
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIES)
    raza = models.CharField(max_length=100, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    foto = models.ImageField(upload_to='mascotas/', blank=True, null=True)

    def __str__(self):
        return f'{self.nombre} ({self.get_especie_display()})'


class Turno(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('confirmado', 'Confirmado'),
        ('realizado', 'Realizado'),
        ('cancelado', 'Cancelado'),
    ]
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE, related_name='turnos')
    veterinario = models.ForeignKey(Veterinario, on_delete=models.CASCADE, related_name='turnos')
    fecha_hora = models.DateTimeField()
    motivo = models.CharField(max_length=200)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f'{self.mascota} - {self.veterinario} - {self.fecha_hora.strftime("%d/%m/%Y %H:%M")}'


class HistorialMedico(models.Model):
    turno = models.OneToOneField(Turno, on_delete=models.CASCADE, related_name='historial')
    diagnostico = models.TextField()
    tratamiento = models.TextField()
    peso = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    proxima_visita = models.DateField(null=True, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Historial de {self.turno.mascota} - {self.fecha_registro.strftime("%d/%m/%Y")}'

    class Meta:
        verbose_name = 'Historial Médico'
        verbose_name_plural = 'Historiales Médicos'
