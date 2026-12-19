# GeoBolivia

Geoportal básico sobre Bolivia hecho con **Flask** y **MySQL**.

- **Mapa (Leaflet)**: un marcador por lugar; al hacer clic se ven las imágenes de ese lugar.
- **Mapa (ArcGIS)**: visor embebido de ArcGIS.
- **Galería**: imágenes con título, lugar y descripción, filtrables por departamento.
- **Administración**: con contraseña se pueden agregar imágenes nuevas.

## Cómo levantarlo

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

Para apagar la base: `docker compose down` (añade `-v` para borrar también sus datos).

## Configuración (`.env`)

Ver [`.env.example`](.env.example). Variables: `DB_HOST`, `DB_PORT`, `DB_USER`,
`DB_PASSWORD`, `DB_NAME`, `ADMIN_PASSWORD`, `SECRET_KEY`, `HOST`, `PORT`, `FLASK_DEBUG`.

## Estructura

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

## Subir imágenes

Entra en `/login` con `ADMIN_PASSWORD`. Se aceptan png, jpg, jpeg, webp y gif de hasta
5 MB, y el lugar debe ser uno de la tabla `lugar`.
