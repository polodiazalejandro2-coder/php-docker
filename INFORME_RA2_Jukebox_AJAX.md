# Informe de Práctica · RA2: El Jukebox con AJAX

**Alumno:** Alejandro  
**Módulo:** 0613 Desenvolupament Web en Entorn Servidor  
**Ciclo:** DAW 2 (Desarrollo de Aplicaciones Web)  
**Fecha:** Noviembre 2026  

---

## 1. Introducción y encargo de la ampliación

En la entrega anterior de RA1 conseguimos tener el Jukebox musical funcionando en Docker: podíamos registrarnos, iniciar sesión, escuchar música y gestionar las canciones mediante un CRUD clásico. Sin embargo, cada vez que creábamos, editábamos o eliminábamos una canción, el navegador tenía que recargar la página entera, lo que hacía la experiencia un poco lenta y tosca.

El objetivo de esta segunda práctica (RA2, Bloques 13 al 20) es **mejorar la gestión de la música sin recargas de página** utilizando **AJAX** con la API nativa de JavaScript `fetch()`. Para ello, hemos creado una nueva pantalla privada (`canciones-ajax.php`) y una API en PHP (`api/catalogo.php`) que intercambia datos en formato **JSON**. Todo esto manteniendo intacto el CRUD clásico anterior para poder comparar los dos enfoques.

---

## Bloque 13 – Preparar la ampliación

Lo primero que nos pide el profesor es no empezar de cero ni romper lo que ya teníamos en RA1.

1. **Punto de recuperación:** Hice un commit en Git para guardar el estado funcional de RA1:
   ```bash
   git add .
   git commit -m "Entrega RA1 finalizada: Jukebox en Docker con CRUD clásico"
   ```
2. **Servicios Docker:** Continuamos trabajando en la carpeta `docker/` con el entorno multiservicio en el puerto **8091**. Levanté los contenedores con:
   ```bash
   cd docker
   docker compose up -d
   docker compose ps
   ```
3. **Estructura añadida:** Creamos los archivos nuevos sin tocar los existentes:
   - `docker/src/canciones-ajax.php`: la nueva página privada con la tabla dinámica.
   - `docker/src/api/catalogo.php`: la nueva API REST en PHP.
   - `docker/src/scripts/catalogo-ajax.js`: el script cliente que hace los `fetch` y actualiza el DOM.
   - Los archivos de datos siguen en `/var/www/data/` (`canciones.json` y `usuarios.json`) protegidos fuera de la carpeta pública `src/`.

En la página principal añadí un enlace para poder entrar tanto a la gestión clásica como a la nueva gestión con AJAX:

![Entorno Docker en puerto 8091 con enlaces a ambas gestiones](/C:/server/asociacion-jukebox-php/docs/capturas/b13_01_navegador_entorno_8091.png)

---

## Bloque 14 – Entender la nueva petición y acordar el contrato

Antes de ponerme a tirar código, era fundamental entender cómo viaja la información entre el navegador y el servidor. En el CRUD clásico enviábamos un formulario tradicional que recargaba el documento. Ahora con AJAX el flujo es:

> **Acción del usuario** ➔ **JavaScript (`fetch`)** ➔ **API PHP** ➔ **Lectura/Escritura en `canciones.json`** ➔ **Respuesta JSON** ➔ **JavaScript actualiza la tabla en pantalla**

![Diagrama de flujo de peticiones AJAX y separación de responsabilidades](/C:/server/asociacion-jukebox-php/docs/capturas/b14_01_diagrama_flujo_ajax.png)

### Dos endpoints con responsabilidades distintas:
- `api/canciones.php`: Sigue devolviendo la lista plana que necesita el reproductor musical de la home (`songs[i].src`). No se toca para no romper el reproductor.
- `api/catalogo.php`: Es la nueva API de gestión administrativa. Devuelve siempre un objeto con `ok: true` y los datos actualizados en `data`, o `ok: false` y el mensaje en `error`.

### El contrato explícito de la API:
Acordamos cómo pedir cada operación y qué esperar:
- `GET api/catalogo.php?action=list`: Consulta el catálogo. Responde `200 OK` y `{ ok: true, data: [...] }`.
- `POST api/catalogo.php?action=create`: Añade una canción con los datos en el cuerpo JSON. Responde `201 Created` y la lista nueva.
- `POST api/catalogo.php?action=update`: Modifica una canción enviando su `id` y los campos actualizados. Responde `200 OK`.
- `POST api/catalogo.php?action=delete`: Elimina una canción enviando su `id`. Responde `200 OK`.

Y para los fallos, usamos códigos HTTP estándar en lugar de devolver siempre 200:
- `400`: JSON mal formado o acción desconocida.
- `401`: Falta iniciar sesión.
- `403`: Token CSRF ausente o incorrecto.
- `404`: La canción con ese ID no existe.
- `405`: Método no permitido (por ejemplo, intentar hacer un `GET` para crear).
- `415`: Si no se envía cabecera `application/json`.
- `422`: Datos no válidos (duración negativa, campos vacíos, etc.).

---

## Bloque 15 – Consultar desde PHP y mostrar una tabla fiable

### 1. El endpoint en PHP (`api/catalogo.php`)
Comprueba primero la sesión. Si no hay usuario logueado, responde con `401 Unauthorized` en JSON, **sin redirigir a `login.php` ni escupir HTML** (porque si devolviéramos HTML, `response.json()` en JavaScript daría un error de parseo):

```php
if (!isset($_SESSION['usuario_id']) || !is_int($_SESSION['usuario_id'])) {
    responderJson(401, ['ok' => false, 'error' => 'Debes iniciar sesión.']);
}

if ($action === 'list') {
    if ($metodo !== 'GET') {
        responderJson(405, ['ok' => false, 'error' => 'Método no permitido.'], ['Allow' => 'GET']);
    }
    $canciones = leerCancionesJson();
    responderJson(200, [
        'ok' => true,
        'data' => array_values($canciones)
    ]);
}
```

### 2. Petición en JavaScript con `fetch()` y `async/await`
En `catalogo-ajax.js` usamos una función asíncrona con `try / catch / finally`:

```javascript
async function cargarCatalogo() {
    mostrarMensaje('Cargando catálogo…');
    cambiarEstadoEspera(true);
    try {
        const respuesta = await fetch('api/catalogo.php?action=list');
        const contenido = await respuesta.json();
        
        if (!respuesta.ok || contenido.ok !== true) {
            throw new Error(contenido.error || 'No se pudo consultar el catálogo.');
        }
        cancionesActuales = contenido.data;
        renderizarCanciones(cancionesActuales);
        limpiarMensaje();
    } catch (error) {
        mostrarMensaje(error.message, true);
    } finally {
        cambiarEstadoEspera(false);
    }
}
```

> **¿Qué diferencia hay entre `respuesta.ok` y `contenido.ok`?**  
> `respuesta.ok` comprueba que el código HTTP esté entre 200 y 299 (nivel de red/servidor). `contenido.ok` comprueba el campo booleano de nuestro propio contrato JSON (nivel de lógica de aplicación).

### 3. Pintar la tabla de forma segura (prevención de XSS)
Para dibujar la tabla, vaciamos el `tbody` con `replaceChildren()` y asignamos los datos usando **`textContent`**, **nunca `innerHTML` concatenando cadenas**. De esta forma, si un título contiene caracteres como `<script>` o `<b>`, se muestran como texto plano y no se ejecutan:

```javascript
function renderizarCanciones(canciones) {
    cuerpoTabla.replaceChildren();
    canciones.forEach((cancion) => {
        const fila = document.createElement('tr');
        const celdaTitulo = document.createElement('td');
        celdaTitulo.textContent = cancion.title; // Seguro contra inyecciones XSS
        ...
        fila.append(celdaTitulo, celdaArtista, celdaCategoria, celdaDuracion, celdaAcciones);
        cuerpoTabla.append(fila);
    });
}
```

![Tabla de canciones cargada con AJAX y acciones por fila](/C:/server/asociacion-jukebox-php/docs/capturas/b15_01_navegador_tabla_inicial.png)

![Comprobación en DevTools Network de la petición GET list 200 OK](/C:/server/asociacion-jukebox-php/docs/capturas/b15_02_devtools_network_list_200.png)

---

## Bloque 16 – Alta segura con JSON y protección CSRF

En el alta teníamos dos retos importantes: recibir un cuerpo JSON en PHP y proteger la petición contra ataques CSRF.

### 1. El token CSRF en una etiqueta `<meta>`
En `canciones-ajax.php` publicamos el token de la sesión en el `<head>`:
```html
<meta name="csrf-token" content="<?= escapar(tokenCsrf()) ?>">
```

En JavaScript leemos esa meta y la metemos en la cabecera `X-CSRF-Token`:
```javascript
const respuesta = await fetch('api/catalogo.php?action=create', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRF-Token': tokenCsrf
    },
    body: JSON.stringify(datosCancion)
});
```

En PHP leemos la cabecera con `$_SERVER['HTTP_X_CSRF_TOKEN']` y la comparamos con `hash_equals()`. Si no coincide, devolvemos un **`403 Forbidden`**.

### 2. Leer JSON con `php://input`
Como enviamos `application/json`, PHP no rellena `$_POST`. Tenemos que leer el flujo crudo con `file_get_contents('php://input')` y decodificarlo:

```php
$cuerpo = file_get_contents('php://input');
$objeto = json_decode($cuerpo, false, 512, JSON_THROW_ON_ERROR);
$datos = get_object_vars($objeto);
```

### 3. Validación y protección contra el doble clic
Validamos tanto tipos como valores (título no vacío y max 80, categoría permitida, duración entre 1 y 1800, audio en la lista blanca).  
Además, mientras la petición está en vuelo, JavaScript deshabilita el botón de envío (`operacionEnCurso = true`) para evitar que un doble clic rápido del usuario mande dos altas seguidas.

![Formulario de alta de nueva canción completado](/C:/server/asociacion-jukebox-php/docs/capturas/b16_01_navegador_formulario_alta.png)

![Inspección en Network de la petición POST create 201 Created](/C:/server/asociacion-jukebox-php/docs/capturas/b16_02_devtools_network_create_201.png)

---

## Bloque 17 – Editar la canción elegida

Para editar reutilizamos el mismo formulario pero cambiando su comportamiento:

1. Al hacer clic en "Editar", leemos el `id` del botón (`boton.dataset.id`) y buscamos la canción en memoria con `cancionesActuales.find(c => c.id === id)`.
2. Rellenamos los campos del formulario con los valores de la canción y guardamos su `id` en la variable `idEnEdicion`.
3. El botón cambia a **"Guardar cambios"**, aparece un botón **"Cancelar edición"** y se pone el foco en el campo de título.
4. Si el usuario pulsa **"Cancelar edición"**, el formulario se limpia y vuelve a modo alta sin hacer ninguna petición al servidor.
5. Si guarda, se envía un `POST` a `api/catalogo.php?action=update` con el `id` en el JSON.
6. En PHP, buscamos la canción por `id` dentro del archivo bloqueado, actualizamos sus datos **manteniendo su mismo `id`** y guardamos. Si la canción ya no estuviera (por ejemplo, si alguien la borró desde otra pestaña), la API devuelve un **`404 Not Found`**.

![Modo edición activado con botón Guardar cambios y Cancelar](/C:/server/asociacion-jukebox-php/docs/capturas/b17_01_navegador_modo_edicion.png)

---

## Bloque 18 – Eliminar sin confundir fichas

Para eliminar:
1. Al pulsar "Eliminar", mostramos un aviso de confirmación con `window.confirm`:  
   *¿Estás seguro de que deseas eliminar la canción "..."?*  
   Si el usuario cancela, no se envía nada.
2. Si confirma, se envía un `POST` a `api/catalogo.php?action=delete` con `{ "id": id }`.
3. En PHP se filtra el array quitando esa canción y se reordena con `array_values($canciones)` para que las claves del array sean consecutivas, **pero los `id` de las canciones restantes NO se renumeran**.
4. Tampoco se borra el archivo `.mp3` físico del disco, solo la ficha del catálogo.

![Diálogo de confirmación antes de eliminar una canción](/C:/server/asociacion-jukebox-php/docs/capturas/b18_01_navegador_confirmar_eliminacion.png)

---

## Bloque 19 – Integración y pruebas de límites y fallos

### 1. Comprobación cruzada entre interfaces
Verificamos que tanto el CRUD clásico como el CRUD con AJAX acceden exactamente al mismo archivo `/var/www/data/canciones.json`:
- Añadí una canción desde la pantalla AJAX ➔ abrí `canciones.php` clásico y allí aparecía.
- Edité una canción desde el CRUD clásico ➔ volví a AJAX y los cambios estaban presentes.
- El reproductor de `home.php` sigue consumiendo `api/canciones.php` y reproduciendo los audios sin ningún problema.

![Comprobación del catálogo clásico reflejando los cambios de AJAX](/C:/server/asociacion-jukebox-php/docs/capturas/b19_01_navegador_sincronizacion_clasico.png)

### 2. Tabla de pruebas de errores y límites
En lugar de conformarnos con que "en el caso feliz funciona", probamos todos los errores del contrato:

| Caso probado | Petición enviada | Resultado esperado | Resultado obtenido |
| :--- | :--- | :--- | :--- |
| **Consulta sin sesión** | `GET api/catalogo.php?action=list` sin cookies | `401 Unauthorized` (JSON) | `401 Unauthorized` |
| **Petición sin CSRF** | `POST api/catalogo.php?action=create` sin cabecera | `403 Forbidden` (JSON) | `403 Forbidden` |
| **Método incorrecto** | `GET api/catalogo.php?action=create` | `405 Method Not Allowed` (`Allow: POST`) | `405 Method Not Allowed` |
| **Tipo no JSON** | `POST` con `Content-Type: text/plain` | `415 Unsupported Media Type` | `415 Unsupported Media Type` |
| **JSON roto / mal escrito**| `POST` con sintaxis rota `{ "title": ...` | `400 Bad Request` | `400 Bad Request` |
| **Duración negativa** | `POST` con `duration: -50` | `422 Unprocessable Entity` | `422 Unprocessable Entity` |
| **ID inexistente** | `POST ?action=update` con `id: 99999` | `404 Not Found` | `404 Not Found` |
| **Doble clic en guardar** | Dos clics rápidos seguidos | Se ignora el segundo clic | 1 sola petición |
| **Modo Offline** | Desconectar red en DevTools | Mensaje de error legible sin romperse | Mensaje en pantalla |

![Batería de pruebas de fallos y respuestas HTTP en DevTools](/C:/server/asociacion-jukebox-php/docs/capturas/b19_02_devtools_red_pruebas_fallos.png)

---

## Bloque 20 – Entrega, preguntas clave y autoevaluación

### Respuestas a las preguntas de defensa del examen:

1. **¿Dónde se ejecuta PHP y dónde JavaScript?**  
   PHP se ejecuta en el servidor (dentro del contenedor Docker), donde tiene acceso directo a los archivos privados y a las sesiones. JavaScript se ejecuta en el navegador del usuario (cliente), donde gestiona la interacción visual y las llamadas a la red con `fetch`.

2. **¿Qué hace `await`?**  
   `await` espera a que una promesa se resuelva (por ejemplo, la respuesta de red de `fetch` o la lectura del cuerpo JSON con `response.json()`) sin congelar el navegador. Solo se puede usar dentro de funciones declaradas con `async`.

3. **¿Por qué `response.ok` no es lo mismo que `contenido.ok`?**  
   `response.ok` indica que el servidor respondió con un código HTTP entre 200 y 299. `contenido.ok` es un campo booleano que inventamos nosotros en nuestro JSON para avisar a JavaScript de si la operación de catálogo fue correcta o no.

4. **¿Por qué se valida de nuevo en el servidor si ya valida el cliente?**  
   Porque la validación en HTML5 o JavaScript se puede saltar muy fácilmente (con Postman, curl o desactivando JavaScript en el navegador). El servidor nunca debe confiar en lo que le envían desde fuera: la validación en PHP es la única que garantiza la seguridad.

5. **¿Qué diferencia hay entre la cookie de sesión y el token CSRF?**  
   La cookie de sesión identifica quién es el usuario que navega. Pero como el navegador la envía automáticamente en todas las peticiones, un atacante desde otra web podría engañar al navegador para que haga peticiones en su nombre. El token CSRF es un valor secreto que solo conoce nuestra página y que el navegador no envía automáticamente; por eso demuestra que la petición viene de nuestro formulario legítimo.

6. **¿Por qué el ID de una canción no es su número de fila?**  
   Porque si borras la fila 2, la fila 3 pasa a ser la 2. Si usáramos el número de fila, acabaríamos editando o borrando canciones que no tocan. El `id` es un número único que nunca cambia mientras la canción exista.

---

### Matriz de aceptación final:

![Matriz de aceptación y cobertura de requisitos de RA2](/C:/server/asociacion-jukebox-php/docs/capturas/b20_01_matriz_aceptacion_ra2.png)

---

## Conclusiones personales del estudiante

Esta segunda parte de la práctica me ha parecido muy útil porque es exactamente como funcionan las páginas web modernas. Al principio me costó un poco entender por qué `file_get_contents('php://input')` era necesario en lugar del típico `$_POST`, y también cómo pasar el token CSRF por la cabecera `X-CSRF-Token`. Pero una vez implementado, ver cómo la tabla se actualiza al instante sin parpadeos ni recargas de página deja una aplicación mucho más profesional.

Todos los requisitos de los bloques 13 al 20 han sido completados, probados y documentados.
