# 🐾 VetCare - Sistema de Gestión Clínica Veterinaria

Sistema web desarrollado con Django para la gestión integral de una clínica veterinaria. Que permite administrar mascotas, dueños, veterinarios, turnos e historiales médicos. 

---

## Tecnologías utilizadas

- **Python 3.12**
- **Django 6.0**
- **SQLite** (base de datos)
- **Bootstrap 5** (estilos)
- **Pillow** (manejo de imágenes)

---

## Modelos

| Modelo | Descripción |
|--------|-------------|
| `Usuario` | Usuario personalizado con AbstractUser, incluye foto y teléfono |
| `Especialidad` | Especialidades médicas veterinarias |
| `Veterinario` | Profesionales con matrícula y foto (ImageField) |
| `Duenio` | Dueños de mascotas vinculados a un usuario |
| `Mascota` | Pacientes con foto (ImageField), especie y raza |
| `Turno` | Citas entre mascota y veterinario con estados |
| `HistorialMedico` | Diagnóstico y tratamiento vinculado a un turno |

## Grupos y permisos

| Grupo | Permisos |
|-------|----------|
| **Recepcionista** | Ver/crear/editar mascotas y turnos |
| **Veterinario** | CRUD completo de mascotas, turnos e historiales |

---

## Capturas del sistema

### Página de inicio
![Home](docs/screenshots/home.png)

### Iniciar sesión
![Login](docs/screenshots/login.png)

### Lista de mascotas
![Mascotas](docs/screenshots/mascotas.png)

### Formulario nueva mascota
![Nueva Mascota](docs/screenshots/nueva_mascota.png)

### Lista de turnos
![Turnos](docs/screenshots/turnos.png)

### Panel de administración
![Admin](docs/screenshots/admin.png)

---

## Instalación y ejecución

```bash
# 1. Clonar el repositorio
git clone https://github.com/Dsan04/clinica_veterinaria.git
cd clinica_veterinaria

# 2. Crear entorno virtual e instalar dependencias
python -m venv env
env\Scripts\activate        # Windows
pip install django pillow

# 3. Aplicar migraciones
python manage.py migrate

# 4. Crear grupos y permisos
python setup_grupos.py

# 5. Crear superusuario
python manage.py createsuperuser

# 6. Correr el servidor
python manage.py runserver
```

Accedé en: **http://127.0.0.1:8000**
Panel admin: **http://127.0.0.1:8000/admin**
