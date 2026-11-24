# Bloque 13: Preparar la ampliación

## Objetivo y contexto
Este bloque prepara la ampliación de la práctica (RA2) sobre la base del proyecto anterior (RA1).
Se mantiene intacto el entorno multiservicio en el puerto `8091` (`docker/compose.yaml`), sin alterar la etapa inicial de `8090`.

## Punto de recuperación
- Rama de Git / commit: `git commit -m "Entrega RA1 completada: Jukebox inicial con CRUD clásico"`
- Copia de seguridad: se preservan los archivos `/data/canciones.json` y `/data/usuarios.json` en `/var/www/data`.

## Estructura de archivos incorporada
```
docker/
  src/
    canciones-ajax.php       # Nueva interfaz interactiva para el catálogo
    api/
      canciones.php          # API existente para el reproductor de audio
      catalogo.php           # Nueva API REST JSON para operaciones CRUD
    scripts/
      reproductor.js         # Reproductor de audio existente
      catalogo-ajax.js       # Lógica cliente con fetch y manipulación del DOM
    lib/                     # Biblioteca de funciones compartidas (sesión, CSRF, validación, JSON)
  data/
    canciones.json           # Almacén privado de canciones
    usuarios.json            # Almacén privado de usuarios
docs/
  13-preparacion-ajax.md     # Notas de preparación
```

## Servicios Docker
- Contenedor web: Apache 2.4 con PHP 8.5 en `http://localhost:8091`.
- Almacén de datos montado fuera de la raíz web en `/var/www/data`.
- Base de datos relacionales configuradas en compose para futuras ampliaciones (PostgreSQL y MariaDB).
