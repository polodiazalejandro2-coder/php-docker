# Bloque 18: Eliminar canciones sin confundir fichas

## Confirmación previa
- Al pulsar el botón "Eliminar", se solicita confirmación explícita al usuario mediante `window.confirm`, mostrando el título de la canción a eliminar.
- Si el usuario cancela el diálogo, no se realiza ninguna petición HTTP.

## Estabilidad de los identificadores
- En una base de datos o catálogo JSON, la posición o fila no es el identificador.
- Si existen los identificadores 1, 4 y 7 y se elimina el 4, las canciones restantes conservan los identificadores 1 y 7.
- En PHP se elimina el elemento correspondiente y se reindexa el array con `array_values($canciones)` para asegurar un JSON válido tipo lista `[...]`, pero **sin modificar los valores del campo `id`**.
- La API responde con `200 OK` y el catálogo actualizado.
- La eliminación de la ficha en el catálogo no borra el archivo físico de audio (`.mp3`) del servidor.
