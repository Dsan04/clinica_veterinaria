"""
Script para crear grupos y permisos iniciales.
Ejecutar con: python manage.py shell < setup_grupos.py
"""
import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica_veterinaria.settings')
django.setup()

from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from veterinaria.models import Mascota, Turno, HistorialMedico, Veterinario, Duenio

# Grupo Recepcionista: puede crear/editar turnos y mascotas, no eliminar
recepcionista, _ = Group.objects.get_or_create(name='Recepcionista')
permisos_recepcionista = Permission.objects.filter(
    content_type__app_label='veterinaria',
    codename__in=[
        'add_mascota', 'change_mascota', 'view_mascota',
        'add_turno', 'change_turno', 'view_turno',
        'view_veterinario', 'view_duenio',
    ]
)
recepcionista.permissions.set(permisos_recepcionista)
print(f'Grupo "Recepcionista" creado con {permisos_recepcionista.count()} permisos.')

# Grupo Veterinario: acceso completo a historial, turnos y mascotas
veterinario_group, _ = Group.objects.get_or_create(name='Veterinario')
permisos_vet = Permission.objects.filter(
    content_type__app_label='veterinaria',
    codename__in=[
        'add_mascota', 'change_mascota', 'view_mascota', 'delete_mascota',
        'add_turno', 'change_turno', 'view_turno', 'delete_turno',
        'add_historialmedico', 'change_historialmedico', 'view_historialmedico',
        'view_veterinario', 'view_duenio',
    ]
)
veterinario_group.permissions.set(permisos_vet)
print(f'Grupo "Veterinario" creado con {permisos_vet.count()} permisos.')

print('Grupos creados exitosamente.')
