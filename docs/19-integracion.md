# Bloque 19: Integrar y probar los límites y fallos

## Convivencia entre pantallas
- `home.php`: incluye el reproductor de audio y enlaces a la gestión clásica y a la gestión AJAX.
- `canciones.php`: CRUD clásico basado en formularios tradicionales que recargan la página.
- `canciones-ajax.php`: interfaz dinámica con Fetch que actualiza la tabla sin recarga.
- Ambas gestiones comparten el mismo archivo `/var/www/data/canciones.json` bajo bloqueo exclusivo. Cualquier modificación hecha en AJAX se refleja inmediatamente en el CRUD clásico y viceversa.

## Matriz de pruebas de errores y límites

| Caso de prueba | Acción ejecutada | Resultado esperado | Resultado obtenido |
| :--- | :--- | :--- | :--- |
| **Consulta sin sesión** | `GET api/catalogo.php?action=list` sin cookie | `401 Unauthorized` con JSON de error | `401 Unauthorized` |
| **POST sin token CSRF** | `POST api/catalogo.php?action=create` sin cabecera | `403 Forbidden` con JSON de error | `403 Forbidden` |
| **Método incorrecto** | `GET api/catalogo.php?action=create` | `405 Method Not Allowed` y cabecera `Allow: POST` | `405 Method Not Allowed` |
| **Content-Type no JSON** | `POST` con `Content-Type: text/plain` | `415 Unsupported Media Type` | `415 Unsupported Media Type` |
| **JSON mal formado** | `POST` con cuerpo `{ title: "Falta comilla` | `400 Bad Request` | `400 Bad Request` |
| **Duración inválida** | `POST` con `duration: -50` o `0` | `422 Unprocessable Entity` | `422 Unprocessable Entity` |
| **Edición ID inexistente** | `POST ?action=update` con `id: 99999` | `404 Not Found` | `404 Not Found` |
| **Doble clic en guardar** | Dos clics rápidos en el botón | Solo una petición procesada (botón deshabilitado) | Una sola petición |
| **Pérdida de conexión** | Activar modo Offline en DevTools | Mensaje de error legible sin romper la pantalla | "Error de conexión..." |
