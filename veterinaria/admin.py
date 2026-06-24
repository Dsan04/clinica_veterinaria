from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Especialidad, Veterinario, Duenio, Mascota, Turno, HistorialMedico


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'es_veterinario', 'is_active')
    list_filter = ('es_veterinario', 'is_active', 'groups')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    fieldsets = UserAdmin.fieldsets + (
        ('Datos adicionales', {'fields': ('es_veterinario', 'telefono', 'foto')}),
    )


@admin.register(Especialidad)
class EspecialidadAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)
    ordering = ('nombre',)


@admin.register(Veterinario)
class VeterinarioAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'especialidad', 'matricula')
    list_filter = ('especialidad',)
    search_fields = ('usuario__first_name', 'usuario__last_name', 'matricula')
    ordering = ('usuario__last_name',)


@admin.register(Duenio)
class DuenioAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'dni', 'direccion')
    search_fields = ('usuario__first_name', 'usuario__last_name', 'dni')
    ordering = ('usuario__last_name',)


@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'especie', 'raza', 'duenio')
    list_filter = ('especie',)
    search_fields = ('nombre', 'raza', 'duenio__usuario__last_name')
    ordering = ('nombre',)


@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ('mascota', 'veterinario', 'fecha_hora', 'motivo', 'estado')
    list_filter = ('estado', 'veterinario', 'fecha_hora')
    search_fields = ('mascota__nombre', 'veterinario__usuario__last_name', 'motivo')
    ordering = ('-fecha_hora',)
    date_hierarchy = 'fecha_hora'


@admin.register(HistorialMedico)
class HistorialMedicoAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'diagnostico', 'peso', 'proxima_visita', 'fecha_registro')
    list_filter = ('proxima_visita',)
    search_fields = ('turno__mascota__nombre', 'diagnostico', 'tratamiento')
    ordering = ('-fecha_registro',)
