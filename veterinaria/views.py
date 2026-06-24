from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .models import Mascota, Turno, HistorialMedico, Veterinario, Duenio, Especialidad
from .forms import RegistroForm, MascotaForm, TurnoForm, HistorialMedicoForm


def home(request):
    return render(request, 'home.html')


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Registro exitoso! Bienvenido/a.')
            return redirect('home')
    else:
        form = RegistroForm()
    return render(request, 'registro.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# --- MASCOTAS ---

@login_required
def mascota_lista(request):
    mascotas = Mascota.objects.select_related('duenio__usuario').all()
    return render(request, 'mascotas/lista.html', {'mascotas': mascotas})


@login_required
def mascota_detalle(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    return render(request, 'mascotas/detalle.html', {'mascota': mascota})


@permission_required('veterinaria.add_mascota', raise_exception=True)
def mascota_crear(request):
    if request.method == 'POST':
        form = MascotaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mascota registrada correctamente.')
            return redirect('mascota_lista')
    else:
        form = MascotaForm()
    return render(request, 'mascotas/form.html', {'form': form, 'titulo': 'Nueva Mascota'})


@permission_required('veterinaria.change_mascota', raise_exception=True)
def mascota_editar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == 'POST':
        form = MascotaForm(request.POST, request.FILES, instance=mascota)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mascota actualizada.')
            return redirect('mascota_lista')
    else:
        form = MascotaForm(instance=mascota)
    return render(request, 'mascotas/form.html', {'form': form, 'titulo': 'Editar Mascota'})


@permission_required('veterinaria.delete_mascota', raise_exception=True)
def mascota_eliminar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == 'POST':
        mascota.delete()
        messages.success(request, 'Mascota eliminada.')
        return redirect('mascota_lista')
    return render(request, 'mascotas/confirmar_eliminar.html', {'objeto': mascota, 'tipo': 'mascota'})


# --- TURNOS ---

@login_required
def turno_lista(request):
    turnos = Turno.objects.select_related('mascota', 'veterinario__usuario').order_by('-fecha_hora')
    return render(request, 'turnos/lista.html', {'turnos': turnos})


@login_required
def turno_detalle(request, pk):
    turno = get_object_or_404(Turno, pk=pk)
    return render(request, 'turnos/detalle.html', {'turno': turno})


@permission_required('veterinaria.add_turno', raise_exception=True)
def turno_crear(request):
    if request.method == 'POST':
        form = TurnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Turno creado correctamente.')
            return redirect('turno_lista')
    else:
        form = TurnoForm()
    return render(request, 'turnos/form.html', {'form': form, 'titulo': 'Nuevo Turno'})


@permission_required('veterinaria.change_turno', raise_exception=True)
def turno_editar(request, pk):
    turno = get_object_or_404(Turno, pk=pk)
    if request.method == 'POST':
        form = TurnoForm(request.POST, instance=turno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Turno actualizado.')
            return redirect('turno_lista')
    else:
        form = TurnoForm(instance=turno)
    return render(request, 'turnos/form.html', {'form': form, 'titulo': 'Editar Turno'})


@permission_required('veterinaria.delete_turno', raise_exception=True)
def turno_eliminar(request, pk):
    turno = get_object_or_404(Turno, pk=pk)
    if request.method == 'POST':
        turno.delete()
        messages.success(request, 'Turno eliminado.')
        return redirect('turno_lista')
    return render(request, 'turnos/confirmar_eliminar.html', {'objeto': turno, 'tipo': 'turno'})


# --- VETERINARIOS ---

@login_required
def veterinario_lista(request):
    veterinarios = Veterinario.objects.select_related('usuario', 'especialidad').all()
    return render(request, 'veterinarios/lista.html', {'veterinarios': veterinarios})


# --- HISTORIAL ---

@login_required
def historial_lista(request):
    historiales = HistorialMedico.objects.select_related('turno__mascota').order_by('-fecha_registro')
    return render(request, 'historial/lista.html', {'historiales': historiales})


@permission_required('veterinaria.add_historialmedico', raise_exception=True)
def historial_crear(request):
    if request.method == 'POST':
        form = HistorialMedicoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Historial registrado.')
            return redirect('historial_lista')
    else:
        form = HistorialMedicoForm()
    return render(request, 'historial/form.html', {'form': form, 'titulo': 'Nuevo Historial'})
