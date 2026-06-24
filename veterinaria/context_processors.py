from .models import Turno


def turnos_pendientes(request):
    if request.user.is_authenticated:
        cantidad = Turno.objects.filter(estado='pendiente').count()
    else:
        cantidad = 0
    return {'turnos_pendientes': cantidad}
