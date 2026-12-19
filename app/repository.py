from .db import obtener_conexion


def _normalizar(fila):
    """Las imagenes antiguas guardan solo el nombre de archivo (viven en static/image)."""
    if fila and fila['image'] and '/' not in fila['image']:
        fila['image'] = 'image/' + fila['image']
    return fila


def insertar_imagen(titulo, ciudad, ruta_imagen, descripcion):
    conexion = obtener_conexion()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "INSERT INTO image(titulo, ciudad, image, descripcion) VALUES (%s, %s, %s, %s)",
                (titulo, ciudad, ruta_imagen, descripcion))
        conexion.commit()
    finally:
        conexion.close()


def listar_imagenes(departamento=None):
    sql = "SELECT id, titulo, ciudad, image, descripcion FROM image"
    params = ()
    if departamento:
        sql += " WHERE ciudad = %s OR ciudad LIKE CONCAT(%s, ': %%')"
        params = (departamento, departamento)
    sql += " ORDER BY id DESC"
    conexion = obtener_conexion()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(sql, params)
            return [_normalizar(f) for f in cursor.fetchall()]
    finally:
        conexion.close()


def obtener_imagen(id_imagen):
    conexion = obtener_conexion()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT id, titulo, ciudad, image, descripcion FROM image WHERE id = %s",
                (id_imagen,))
            return _normalizar(cursor.fetchone())
    finally:
        conexion.close()


def listar_lugares():
    conexion = obtener_conexion()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT id, departamento, nombre, lat, lng FROM lugar ORDER BY departamento, nombre")
            lugares = cursor.fetchall()
    finally:
        conexion.close()
    for lugar in lugares:
        lugar['lat'] = float(lugar['lat'])
        lugar['lng'] = float(lugar['lng'])
        lugar['etiqueta'] = f"{lugar['departamento']}: {lugar['nombre']}"
    return lugares


def listar_departamentos():
    return sorted({lugar['departamento'] for lugar in listar_lugares()})
