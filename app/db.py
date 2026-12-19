import pymysql
from pymysql.cursors import DictCursor
from flask import current_app


def obtener_conexion():
    cfg = current_app.config
    return pymysql.connect(host=cfg['DB_HOST'],
                           port=cfg['DB_PORT'],
                           user=cfg['DB_USER'],
                           password=cfg['DB_PASSWORD'],
                           db=cfg['DB_NAME'],
                           charset='utf8mb4',
                           cursorclass=DictCursor)
