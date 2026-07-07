CREATE TABLE productos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    producto VARCHAR(150), 
    activo BOOLEAN NOT NULL DEFAULT TRUE
);
INSERT INTO productos (nombre, precio, activo) VALUES 
('Mouse Óptico Inalámbrico', 19.99,'Electrónico', TRUE),
('Monitor Gamer 24"', 185.00,'Electrónico', TRUE),
('Audífonos con Micrófono', 32.00,'Electrónico', FALSE),
('Alfombrilla para Mouse XL', 12.50,'Electrónico', TRUE);

select * from productos
