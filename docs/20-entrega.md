# Bloque 20: Entrega, autoevaluación y preguntas de defensa

## Guion de demostración técnica
1. **Inicio de sesión**: Acceso mediante cuenta autorizada y entrada a `home.php`.
2. **Navegación a AJAX**: Entrada a `canciones-ajax.php`, apertura de la pestaña Red (Network) filtrando por `Fetch/XHR`.
3. **Alta asíncrona**: Rellenar el formulario y pulsar "Añadir canción". Demostración de que no hay navegación `Document`, se emite un `POST 201 Created` y la nueva fila aparece en la tabla.
4. **Edición**: Selección de una canción, modificación de título y duración, guardado con `POST 200 OK` comprobando que el `id` no cambia.
5. **Eliminación**: Confirmación con diálogo y borrado con `POST 200 OK` comprobando la estabilidad de los IDs restantes.
6. **Comprobación cruzada**: Apertura de `canciones.php` (clásico) para verificar que los datos están sincronizados en el mismo `canciones.json`.

## Preguntas clave del examen y respuestas

### 1. ¿Dónde se ejecuta PHP y dónde JavaScript?
PHP se ejecuta exclusivamente en el servidor (dentro del contenedor Docker), teniendo acceso al sistema de archivos privado y a las sesiones. JavaScript se ejecuta en el navegador web del cliente, interactuando con el DOM y enviando peticiones de red asíncronas con `fetch()`.

### 2. ¿Qué hace `await`?
Pausa de manera no bloqueante la ejecución de una función `async` hasta que la promesa asociada se resuelve (o es rechazada), permitiendo escribir código asíncrono con una sintaxis limpia y secuencial sin congelar la interfaz de usuario.

### 3. ¿Por qué `response.ok` no es lo mismo que `contenido.ok`?
- `response.ok` es una propiedad nativa de la API Fetch que indica si el código de estado HTTP se encuentra en el rango de éxito (entre `200` y `299`).
- `contenido.ok` es un campo booleano definido en nuestro propio contrato JSON de la API para indicar si la operación de negocio tuvo éxito según las reglas de la aplicación.

### 4. ¿Por qué se valida de nuevo en el servidor si ya valida el cliente?
Porque la validación en el cliente es solo una ayuda visual para el usuario. Cualquier persona o herramienta externa (como Postman o curl) puede saltarse el formulario web y enviar peticiones directas manipuladas al servidor. La validación en el servidor es la única que garantiza la seguridad y la integridad de los datos.

### 5. ¿Qué diferencia hay entre una cookie de sesión y un token CSRF?
- La **cookie de sesión** (`JUKEBOXSESSID`) identifica quién es el usuario autenticado y el navegador la adjunta automáticamente en cada petición al mismo origen.
- El **token CSRF** demuestra que la petición proviene conscientemente de un formulario legítimo de nuestra aplicación y no de un sitio web de terceros que intente realizar acciones en nombre del usuario (ataque Cross-Site Request Forgery).

### 6. ¿Por qué el `id` no es el número de fila?
El número de fila es una posición visual temporal que cambia en cuanto se eliminan o reordenan elementos. El `id` es un identificador unívoco y persistente que acompaña a la entidad durante todo su ciclo de vida.

## Autoevaluación del prototipo
- **Lo que funciona**: El flujo CRUD completo funciona sin recargas de página, con validación robusta en servidor, protección CSRF, bloqueo de concurrencia y sincronización perfecta con la versión clásica.
- **Limitaciones actuales**: Los datos se almacenan en un archivo JSON en lugar de una base de datos relacional (MySQL/PostgreSQL), por lo que está pensado para un volumen moderado de registros con fines didácticos.
