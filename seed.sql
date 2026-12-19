SET NAMES utf8mb4;

INSERT IGNORE INTO lugar (departamento, nombre, lat, lng) VALUES
('Beni', 'Rurrenabaque', -14.442222, -67.528333),
('Beni', 'San Borja', -14.851950, -66.749540),
('Beni', 'Trinidad', -14.833300, -64.900000),
('Cochabamba', 'Cochabamba', -17.389500, -66.156800),
('La Paz', 'Charazani', -15.216600, -69.044200),
('La Paz', 'La Paz', -16.500000, -68.150000),
('La Paz', 'Sorata', -15.773050, -68.649730),
('Oruro', 'Oruro', -17.983300, -67.150000),
('Pando', 'Cobija', -11.026700, -68.769200),
('Potosí', 'Potosí', -19.583600, -65.753100),
('Santa Cruz', 'Santa Cruz de la Sierra', -17.783300, -63.182100),
('Chuquisaca', 'Sucre', -19.019600, -65.261900),
('Tarija', 'Tarija', -21.535500, -64.729600);

INSERT INTO image (titulo, ciudad, image, descripcion)
SELECT * FROM (
  SELECT 'Vista de ejemplo 1' AS titulo, 'La Paz: La Paz' AS ciudad, 'image/Antes1.png' AS image, 'Dato de ejemplo para probar la galería.' AS descripcion
  UNION ALL SELECT 'Vista de ejemplo 2', 'Cochabamba: Cochabamba', 'image/Despues1.png', 'Dato de ejemplo para probar la galería.'
  UNION ALL SELECT 'Vista de ejemplo 3', 'Santa Cruz: Santa Cruz de la Sierra', 'image/despues2.png', 'Dato de ejemplo para probar la galería.'
) AS ejemplo
WHERE NOT EXISTS (SELECT 1 FROM image);
