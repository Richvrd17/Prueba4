# Fudo REST — Backend Django (TI3041 — Hito 4)

Backend API RESTful para la aplicación **Fudo REST** (carta digital gastronómica interactiva), desarrollado como Evaluación Sumativa Hito 4 de la asignatura **Programación Back End (TI3041)** de INACAP.

- **Front-End (provisto por el docente):** Vite + Vanilla JS en `http://localhost:5173`
- **Back-End (este repositorio):** Django 5.2 + Django REST Framework + SimpleJWT + CORS + Pillow

---

## Tecnologías

| Componente | Versión |
|---|---|
| Python | 3.12 |
| Django | 5.2 LTS |
| Django REST Framework | 3.18 |
| djangorestframework-simplejwt | 5.5 |
| django-cors-headers | 4.9 |
| Pillow | 13.0 |
| Base de datos | SQLite (incluida) |

---

## Instalación y ejecución

```bash
# 1. Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Aplicar migraciones
python manage.py migrate

# 4. (Opcional) Crear superusuario
python manage.py createsuperuser

# 5. Levantar el servidor en 127.0.0.1:8000
python manage.py runserver 127.0.0.1:8000