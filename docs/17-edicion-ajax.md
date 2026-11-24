# Bloque 17: Editar la canción elegida

## Transición a modo edición
1. El usuario pulsa el botón "Editar" en una fila de la tabla.
2. El listener obtiene el `id` desde `boton.dataset.id` y busca la canción en el array local de JavaScript con `cancionesActuales.find()`.
3. Se rellenan los campos del formulario con los valores actuales.
4. Se almacena el `id` en la variable `idEnEdicion`.
5. El botón principal pasa a mostrar el texto "Guardar cambios", se muestra el botón "Cancelar edición" y se coloca el foco en el campo de título.

## Acción de cancelar
- Al pulsar "Cancelar edición", se limpia el formulario, se oculta el botón de cancelación, se restablece el texto a "Añadir canción" y se vacía `idEnEdicion`.
- Esta acción se resuelve 100% en el cliente: no emite ninguna petición de red ni modifica archivos en el servidor.

## Guardado en PHP (`action=update`)
- Se envía una petición `POST api/catalogo.php?action=update` con el `id` y los campos editados.
- En PHP se valida el `id` y los datos.
- Dentro de la operación atómica protegida por bloqueo (`flock`), se localiza la canción por su `id`, se actualizan sus propiedades conservando el mismo identificador y se guardan los cambios.
- Si la canción ya no existe (por ejemplo, eliminada desde otra pestaña), la API responde con un código `404 Not Found`.
