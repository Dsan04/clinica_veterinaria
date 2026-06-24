from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario, Mascota, Turno, HistorialMedico


BOOTSTRAP_INPUT = {'class': 'form-control'}
BOOTSTRAP_SELECT = {'class': 'form-select'}


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs=BOOTSTRAP_INPUT))
    first_name = forms.CharField(max_length=100, required=True, label='Nombre', widget=forms.TextInput(attrs=BOOTSTRAP_INPUT))
    last_name = forms.CharField(max_length=100, required=True, label='Apellido', widget=forms.TextInput(attrs=BOOTSTRAP_INPUT))
    telefono = forms.CharField(max_length=20, required=False, label='Teléfono', widget=forms.TextInput(attrs=BOOTSTRAP_INPUT))

    class Meta:
        model = Usuario
        fields = ('username', 'first_name', 'last_name', 'email', 'telefono', 'password1', 'password2')
        widgets = {'username': forms.TextInput(attrs=BOOTSTRAP_INPUT)}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in ('password1', 'password2'):
            self.fields[field].widget.attrs.update(BOOTSTRAP_INPUT)


class MascotaForm(forms.ModelForm):
    class Meta:
        model = Mascota
        fields = ('nombre', 'especie', 'raza', 'fecha_nacimiento', 'foto', 'duenio')
        widgets = {
            'nombre': forms.TextInput(attrs=BOOTSTRAP_INPUT),
            'especie': forms.Select(attrs=BOOTSTRAP_SELECT),
            'raza': forms.TextInput(attrs=BOOTSTRAP_INPUT),
            'fecha_nacimiento': forms.DateInput(attrs={**BOOTSTRAP_INPUT, 'type': 'date'}),
            'foto': forms.FileInput(attrs=BOOTSTRAP_INPUT),
            'duenio': forms.Select(attrs=BOOTSTRAP_SELECT),
        }


class TurnoForm(forms.ModelForm):
    class Meta:
        model = Turno
        fields = ('mascota', 'veterinario', 'fecha_hora', 'motivo', 'estado', 'observaciones')
        widgets = {
            'mascota': forms.Select(attrs=BOOTSTRAP_SELECT),
            'veterinario': forms.Select(attrs=BOOTSTRAP_SELECT),
            'fecha_hora': forms.DateTimeInput(attrs={**BOOTSTRAP_INPUT, 'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
            'motivo': forms.TextInput(attrs=BOOTSTRAP_INPUT),
            'estado': forms.Select(attrs=BOOTSTRAP_SELECT),
            'observaciones': forms.Textarea(attrs={**BOOTSTRAP_INPUT, 'rows': 3}),
        }


class HistorialMedicoForm(forms.ModelForm):
    class Meta:
        model = HistorialMedico
        fields = ('turno', 'diagnostico', 'tratamiento', 'peso', 'proxima_visita')
        widgets = {
            'turno': forms.Select(attrs=BOOTSTRAP_SELECT),
            'diagnostico': forms.Textarea(attrs={**BOOTSTRAP_INPUT, 'rows': 3}),
            'tratamiento': forms.Textarea(attrs={**BOOTSTRAP_INPUT, 'rows': 3}),
            'peso': forms.NumberInput(attrs=BOOTSTRAP_INPUT),
            'proxima_visita': forms.DateInput(attrs={**BOOTSTRAP_INPUT, 'type': 'date'}),
        }
