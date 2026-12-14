# Sistema de Gestión de Incidencias Viales — Municipalidad de Curicó (Django Completo)

**Asignatura:** Proyecto de Integración (Sección D-IEI-N6-P1-C1)  
**Docente:** David Eduardo Zuñiga Rubilar  
**Integrantes:** Bastián Sepúlveda – Rodrigo Morales  

## Tecnologías Implementadas (según EVA1, EVA2 y EVA3)
- **Backend & Web Framework:** Python 3 + Django 5 + Django REST Framework (DRF)
- **Autenticación & Seguridad:** JWT (`djangorestframework-simplejwt`), hash PBKDF2 nativo, control de acceso por roles (`CIUDADANO`, `DOM`, `TRANSITO`, `ADMIN`) y anonimización pública (Ley N.º 19.628 / Ley N.º 21.719).
- **Base de Datos:** Configurado para **PostgreSQL + PostGIS (Amazon RDS)** mediante `USE_POSTGRES=True`, con respaldo automático en **SQLite** para ejecución local inmediata en un clic.
- **Almacenamiento de Evidencias:** Preparado para **Amazon S3 (`django-storages` + `boto3`)** mediante `USE_S3=True`, con almacenamiento local `/media/` para pruebas en local.
- **Mapas & Geolocalización:** Mapa interactivo en Curicó con captura de coordenadas y **mapa de calor (Heatmap)** para priorización de cuadrillas municipales.

## Cómo Ejecutar el Proyecto Localmente

### Opción 1: Ejecución automática en Windows
Haz doble clic en **`iniciar_windows.bat`** (o ejecútalo en terminal). Creará el entorno virtual, instalará dependencias, aplicará migraciones, cargará datos iniciales de Curicó y levantará el servidor en `http://127.0.0.1:8000/`.

### Opción 2: Ejecución manual (Windows / Linux / Mac)
```bash
python -m venv venv
# En Windows: venv\Scripts\activate
# En Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations incidencias
python manage.py migrate
python manage.py seed_curico
python manage.py runserver
```

### Opción 3: Con Docker + PostgreSQL / PostGIS
```bash
docker-compose up --build
```

## Rutas Disponibles al Ejecutar
- **Portal Ciudadano (Mapa + Formulario):** `http://127.0.0.1:8000/`
- **Dashboard Municipal (DOM / Tránsito + Mapa de Calor):** `http://127.0.0.1:8000/municipal/`
- **API REST (JSON):** `http://127.0.0.1:8000/api/v1/incidencias/`
- **Endpoint JWT Login:** `http://127.0.0.1:8000/api/v1/token/`
- **Panel Administrativo Django:** `http://127.0.0.1:8000/admin/`

## Credenciales de Prueba (creadas por `seed_curico`)
- **Administrador:** `admin` / `admin1234`
- **Inspector DOM:** `inspector_dom` / `curico2026`
- **Inspector Tránsito:** `inspector_transito` / `curico2026`
- **Ciudadano Demo:** `ciudadano_demo` / `curico2026`
