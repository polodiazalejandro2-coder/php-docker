# Bloque 15: Consultar catálogo mediante Fetch y renderizar tabla fiable

## Implementación en PHP (`api/catalogo.php`)
- Comprueba que la sesión está activa:
  ```php
  if (!isset($_SESSION['usuario_id']) || !is_int($_SESSION['usuario_id']) || $_SESSION['usuario_id'] < 1) {
      responderJson(401, ['ok' => false, 'error' => 'Debes iniciar sesión.']);
  }
  ```
- Para `action=list`, exige método `GET` y lee los datos usando `leerCancionesJson()`.
- Responde con código `200` y cuerpo `{ "ok": true, "data": array_values($canciones) }`.

## Implementación en JavaScript (`scripts/catalogo-ajax.js`)
- Función asíncrona `cargarCatalogo()` con bloque `try...catch...finally`.
- Evalúa tanto el estado HTTP (`respuesta.ok`) como el cuerpo de negocio (`contenido.ok === true`).
- Comprueba que los datos recibidos son un array con `Array.isArray(contenido.data)`.

## Renderizado seguro de la tabla
- Utiliza `tbody.replaceChildren()` para vaciar la tabla de manera eficiente.
- Inserta los textos con `elemento.textContent = valor`, evitando cualquier inyección de código HTML o JavaScript malicioso (protección contra XSS).
- Si la lista está vacía, dibuja una fila con `colspan="5"` y el texto `"Todavía no hay canciones en el catálogo."`.
- Almacena el `id` real de cada canción en el atributo de datos `data-id` de los botones de acción para independizar la fila de su índice numérico.
