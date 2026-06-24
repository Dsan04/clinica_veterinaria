from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('registro/', views.registro, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Mascotas
    path('mascotas/', views.mascota_lista, name='mascota_lista'),
    path('mascotas/<int:pk>/', views.mascota_detalle, name='mascota_detalle'),
    path('mascotas/nueva/', views.mascota_crear, name='mascota_crear'),
    path('mascotas/<int:pk>/editar/', views.mascota_editar, name='mascota_editar'),
    path('mascotas/<int:pk>/eliminar/', views.mascota_eliminar, name='mascota_eliminar'),

    # Turnos
    path('turnos/', views.turno_lista, name='turno_lista'),
    path('turnos/<int:pk>/', views.turno_detalle, name='turno_detalle'),
    path('turnos/nuevo/', views.turno_crear, name='turno_crear'),
    path('turnos/<int:pk>/editar/', views.turno_editar, name='turno_editar'),
    path('turnos/<int:pk>/eliminar/', views.turno_eliminar, name='turno_eliminar'),

    # Veterinarios
    path('veterinarios/', views.veterinario_lista, name='veterinario_lista'),

    # Historial
    path('historial/', views.historial_lista, name='historial_lista'),
    path('historial/nuevo/', views.historial_crear, name='historial_crear'),
]
