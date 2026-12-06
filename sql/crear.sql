CREATE DATABASE IF NOT EXISTS inventario_curso CHARACTER SET utf8mb4;
USE inventario_curso;

CREATE TABLE IF NOT EXISTS articulo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL,
    detalle VARCHAR(80) NOT NULL,
    cantidad INT NOT NULL,
    CONSTRAINT ck_articulo_cantidad CHECK (cantidad BETWEEN 0 AND 999)
);
