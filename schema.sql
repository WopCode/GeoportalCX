CREATE TABLE IF NOT EXISTS image (
  id INT AUTO_INCREMENT PRIMARY KEY,
  titulo VARCHAR(255) NOT NULL,
  ciudad VARCHAR(255) NOT NULL,   -- etiqueta "Departamento: Lugar" (ver tabla lugar)
  image VARCHAR(255) NOT NULL,    -- ruta relativa a app/static (p. ej. uploads/xxxx.png)
  descripcion TEXT
) DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS lugar (
  id INT AUTO_INCREMENT PRIMARY KEY,
  departamento VARCHAR(100) NOT NULL,
  nombre VARCHAR(150) NOT NULL,
  lat DECIMAL(9,6) NOT NULL,
  lng DECIMAL(9,6) NOT NULL,
  UNIQUE KEY uq_lugar (departamento, nombre)
) DEFAULT CHARSET=utf8mb4;
