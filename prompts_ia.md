# Bitácora de Prompts de IA — Hito 4 (TI3041)

**Estudiante:** [Tu nombre completo]
**Asignatura:** Programación Back End (TI3041)
**Evaluación:** Sumativa Hito 4 — Fudo REST
**Fecha:** Diciembre 2026

---

## Prompt 1: Configuración de `settings.py` (DRF + CORS + JWT + Media)

- **Rol:** Ingeniero Back-End Django con experiencia en DRF y SimpleJWT.
- **Tarea:** Configurar `settings.py` para un proyecto Django 5.2 que debe servir a un front-end Vite en `http://localhost:5173`, con autenticación JWT y soporte de imágenes multimedia.
- **Contexto:** Proyecto `fudo_backend` con app `api`. Dependencias instaladas: `djangorestframework`, `djangorestframework-simplejwt`, `django-cors-headers`, `pillow`. El front-end consume endpoints `/api/restaurante/`, `/api/categorias/`, `/api/platos/`, `/api/token/`, `/api/token/refresh/`.
- **Formato:** Bloque de código Python con los cambios exactos a aplicar en `settings.py` (`INSTALLED_APPS`, `MIDDLEWARE`, `REST_FRAMEWORK`, `CORS_ALLOWED_ORIGINS`, `MEDIA_URL`, `MEDIA_ROOT`).

**Resultado aplicado:**
- `INSTALLED_APPS`: agregadas `rest_framework`, `rest_framework_simplejwt`, `corsheaders`, `api`.
- `MIDDLEWARE`: `corsheaders.middleware.CorsMiddleware` en primer lugar.
- `CORS_ALLOWED_ORIGINS`: `["http://localhost:5173", "http://127.0.0.1:5173"]`.
- `REST_FRAMEWORK`: `JWTAuthentication` + `IsAuthenticatedOrReadOnly`.
- `MEDIA_URL = "/media/"`, `MEDIA_ROOT = os.path.join(BASE_DIR, "media")`.

---

## Prompt 2: Modelos relacionales (1:N) con imágenes

- **Rol:** Ingeniero Back-End Django.
- **Tarea:** Diseñar los modelos `InfoRestaurante`, `CategoriaMenu` y `Plato` con relación 1:N (`Plato → CategoriaMenu`) y soporte de `ImageField`.
- **Contexto:** El contrato de API del README define los campos exactos: `nombre_fantasia`, `direccion`, `telefono_reservas`, `horario_atencion`, `logo`, `abierto_ahora`; `nombre`, `icono`, `orden`, `activa`; y `codigo`, `nombre`, `descripcion`, `precio`, `imagen`, `disponible`, `es_vegano`, `categoria`.
- **Formato:** Código Python para `api/models.py` con `class Meta` y `__str__`.

**Resultado aplicado:**
- `InfoRestaurante` (singleton, modelo independiente).
- `CategoriaMenu` (modelo padre, `ordering = ["orden", "id"]`).
- `Plato` (modelo hijo con `ForeignKey(CategoriaMenu, on_delete=CASCADE, related_name="platos")`).

---

## Prompt 3: Serializers con validaciones de negocio

- **Rol:** Ingeniero Back-End Django + DRF.
- **Tarea:** Crear `ModelSerializer` para las 3 entidades, incluyendo `categoria_nombre` como `ReadOnlyField` y validaciones personalizadas: precio > 0 y código no puede terminar en `-TST`.
- **Contexto:** El serializer `PlatoSerializer` debe exponer `categoria_nombre` (leído de `categoria.nombre`) y devolver URLs absolutas de imagen cuando recibe `request` en el contexto. La regla `-TST` proviene del "sistema central de Fudo" (sección 3 del README).
- **Formato:** Código Python para `api/serializers.py` con métodos `validate_precio` y `validate_codigo`.

**Resultado aplicado:**
- `validate_precio`: lanza `ValidationError("El precio debe ser mayor a cero.")`.
- `validate_codigo`: si `value.upper().endswith("-TST")`, lanza `ValidationError("Codigo reservado para pruebas internas")`.

---

## Prompt 4: Vistas y ruteo RESTful

- **Rol:** Ingeniero Back-End Django + DRF.
- **Tarea:** Implementar `views.py` y `urls.py` para exponer los endpoints del contrato: `GET /api/restaurante/` (objeto único, AllowAny), `ModelViewSet` para `/api/categorias/` y `/api/platos/` (IsAuthenticatedOrReadOnly), y `TokenObtainPairView`/`TokenRefreshView` en `/api/token/`.
- **Contexto:** `PlatoViewSet` debe aceptar tanto `application/json` como `multipart/form-data` (por la subida de imágenes del modal "+ Agregar Plato").
- **Formato:** Código Python para `api/views.py`, `api/urls.py` y `fudo_backend/urls.py`.

**Resultado aplicado:**
- `InfoRestauranteView(generics.RetrieveAPIView)` con `get_object` → `InfoRestaurante.objects.first()`.
- `CategoriaMenuViewSet` con `get_queryset` filtrando `activa=True`.
- `PlatoViewSet` con `parser_classes = [MultiPartParser, FormParser, JSONParser]`.
- Router de DRF + rutas JWT en `api/urls.py`.
- `static(MEDIA_URL, ...)` en `fudo_backend/urls.py` para servir imágenes en DEBUG.

---

## Prompt 5: Diagnóstico de errores de instalación y compatibilidad

- **Rol:** Soporte técnico de desarrollo Django en Windows.
- **Tarea:** Resolver errores de entorno: `python` no reconocido (usar `py`), política de scripts de PowerShell bloqueando `npm.ps1`, incompatibilidad Django 6.1.4 ↔ SimpleJWT 5.5.1.
- **Contexto:** PC con Windows, Python instalado sin "Add to PATH" (funciona con `py`), Node.js 26, SSD con fallas de reinicio.
- **Formato:** Instrucciones paso a paso con comandos ejecutables en PowerShell.

**Resultado aplicado:**
- `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` para habilitar `npm.ps1`.
- `pip install "Django>=5.2,<6.0"` para compatibilidad con SimpleJWT 5.5.1.
- Uso consistente de `py` en lugar de `python`.

---

## Prompt 6: Pruebas end-to-end del contrato

- **Rol:** QA Engineer con foco en APIs RESTful y JWT.
- **Tarea:** Verificar todos los endpoints del contrato: códigos HTTP (200, 201, 204, 400, 401) y cabecera `Authorization: Bearer <token>` en operaciones protegidas.
- **Contexto:** Front-end Vite en `http://localhost:5173`, backend Django en `http://127.0.0.1:8000`. El superusuario `admin` fue creado con `createsuperuser`.
- **Formato:** Checklist de pruebas con resultado esperado y método de verificación (F12 → Network).

**Resultado aplicado:**
- Login JWT (`POST /api/token/`): 200 OK con `access` y `refresh`.
- PATCH disponibilidad: 200 OK con `Authorization: Bearer`.
- POST crear plato: 201 Created.
- DELETE plato: 204 No Content.
- Precio ≤ 0: 400 con mensaje de validación.
- Código `-TST`: 400 con "Codigo reservado para pruebas internas".
- Sin token en mutación: 401 Unauthorized.

---

## Notas finales

- **Herramientas usadas:** ChatGPT/Claude (asistente IA) para redacción de código y diagnóstico de errores de entorno.
- **Código generado por IA y revisado/ajustado manualmente:** `settings.py`, `models.py`, `serializers.py`, `views.py`, `urls.py`.
- **Datos poblados manualmente en Django Admin:** 1 `InfoRestaurante`, 3 categorías, 8 platos con imágenes.
- **Front-End:** proveído por el docente, no modificado (según README).