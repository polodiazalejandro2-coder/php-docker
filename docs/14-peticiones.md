# Bloque 14: Entender la nueva petición y acordar las operaciones

## Recorrido de una petición AJAX
1. **Acción del usuario**: interactúa con el botón o formulario en el navegador.
2. **JavaScript con Fetch**: intercepta el evento (`preventDefault()`), valida los datos en cliente y lanza una petición asíncrona HTTP con `fetch()`.
3. **API PHP (`api/catalogo.php`)**:
   - Comprueba la sesión activa (devuelve `401` si no existe).
   - Valida el token CSRF para operaciones `POST` (devuelve `403` si falla).
   - Comprueba cabeceras y decodifica el cuerpo JSON mediante `php://input` (devuelve `400`, `415` o `422` según el error).
   - Realiza la operación sobre `/var/www/data/canciones.json` bajo bloqueo exclusivo (`flock`).
4. **Respuesta JSON**: PHP responde con código HTTP adecuado y cuerpo JSON `{ "ok": true, "data": [...] }` o `{ "ok": false, "error": "..." }`.
5. **Actualización del DOM**: JavaScript procesa el JSON recibido y actualiza la tabla en pantalla sin recargar la página.

## Responsabilidades de los endpoints
- `api/canciones.php`: Exclusivo para el reproductor musical de la home. Devuelve un array plano de canciones para reproducir (`src`, etc.).
- `api/catalogo.php`: API de gestión administrativa (CRUD). Devuelve objetos con `{ ok: true, data: [...] }` o `{ ok: false, error: "..." }`.

## Contrato de la API `api/catalogo.php`
| Acción | Método HTTP | URL | Parámetros / Cuerpo | Código de éxito | Respuesta esperada |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Consultar** | `GET` | `?action=list` | Ninguno | `200 OK` | `{"ok": true, "data": [...]}` |
| **Crear** | `POST` | `?action=create` | JSON: `title, artist, category, duration, src` | `201 Created` | `{"ok": true, "data": [...]}` |
| **Editar** | `POST` | `?action=update` | JSON: `id, title, artist, category, duration, src` | `200 OK` | `{"ok": true, "data": [...]}` |
| **Eliminar** | `POST` | `?action=delete` | JSON: `id` | `200 OK` | `{"ok": true, "data": [...]}` |

## Respuestas de error estandarizadas
- `400 Bad Request`: JSON mal formado, sintaxis rota o acción desconocida.
- `401 Unauthorized`: Petición sin sesión iniciada.
- `403 Forbidden`: Token CSRF ausente o no coincidente.
- `404 Not Found`: Canción no encontrada al editar o eliminar.
- `405 Method Not Allowed`: Método HTTP no permitido para la acción (se envía cabecera `Allow`).
- `415 Unsupported Media Type`: Petición POST que no especifica `application/json`.
- `422 Unprocessable Entity`: Datos con tipos o rangos inválidos (ej. duración negativa o campo vacío).
- `500 Internal Server Error`: Error al acceder al archivo JSON en el servidor.
