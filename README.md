<p align="center">
  <img src="app/static/brand/logo.png" alt="GeoBolivia" width="420">
</p>

# 🌎 GeoBolivia

**Geoportal de Bolivia**: un mapa interactivo para explorar lugares del país y una galería de imágenes organizada por departamento.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8-4479A1?logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Leaflet](https://img.shields.io/badge/Leaflet-1.7-199900?logo=leaflet&logoColor=white)

## ✨ Qué hace

- 🗺️ **Mapa Leaflet**: un marcador por lugar (las 9 capitales de departamento y otros sitios). Al hacer clic se ven las imágenes de ese lugar.
- 🧭 **Visor ArcGIS**: mapa de ArcGIS embebido en su propia página.
- 🖼️ **Galería**: imágenes con título, lugar y descripción, filtrables por departamento.
- 🔐 **Administración**: con contraseña se pueden agregar imágenes nuevas (validadas y con protección CSRF).

## 🚀 Cómo levantarlo

Requisitos: Python 3.11+ y Docker.

```powershell
# 1. Base de datos MySQL (grupo "geobolivia", contenedor gb-db, puerto 3307)
docker compose up -d

# 2. Entorno Python
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt

# 3. Configuración
Copy-Item .env.example .env      # y edita ADMIN_PASSWORD y SECRET_KEY

# 4. Arrancar
.\venv\Scripts\python run.py
```

Abre http://127.0.0.1:5000. La primera vez, Docker crea la base `iasgeo` con
`schema.sql` (tablas `image` y `lugar`) y `seed.sql` (13 lugares y 3 imágenes de ejemplo).

Para apagar la base: `docker compose down` (con `-v` también borra sus datos).

## ⚙️ Configuración (`.env`)

Ver [`.env.example`](.env.example).

| Variable | Para qué sirve |
|---|---|
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | Conexión a MySQL |
| `ADMIN_PASSWORD` | Contraseña para entrar y agregar imágenes |
| `SECRET_KEY` | Clave de las sesiones |
| `HOST`, `PORT`, `FLASK_DEBUG` | Servidor de desarrollo |

## 🗂️ Estructura

```
run.py              punto de entrada
app/
  __init__.py       create_app (blueprint, CSRF)
  config.py         configuración desde variables de entorno / .env
  db.py             conexión a MySQL
  repository.py     consultas SQL
  routes.py         rutas y validación de subidas
  templates/        HTML (Jinja2 + Bootstrap)
  static/           css, js/map.js, image/ (ejemplos), uploads/ (subidas, ignorado por git)
schema.sql, seed.sql, docker-compose.yml
```

## 📤 Subir imágenes

Entra en `/login` con `ADMIN_PASSWORD`. Se aceptan png, jpg, jpeg, webp y gif de hasta
5 MB, y el lugar debe ser uno de la tabla `lugar`.
