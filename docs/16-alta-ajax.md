# Bloque 16: Preparar un alta segura con JSON

## Seguridad del formulario
- **Protección CSRF**: En la página `canciones-ajax.php` se incluye la etiqueta `<meta name="csrf-token" content="...">`.
- JavaScript recupera dicho valor y lo añade en la cabecera `X-CSRF-Token` de cada petición `POST`.
- En PHP se verifica con `hash_equals($_SESSION['csrf'], $_SERVER['HTTP_X_CSRF_TOKEN'])`. Si no coincide, se deniega con un `403 Forbidden`.

## Recepción de datos JSON en PHP
- Dado que la petición viaja con `Content-Type: application/json`, los datos no están disponibles en el array `$_POST`.
- Se lee el flujo directo de entrada con `file_get_contents('php://input')`.
- Se decodifica mediante `json_decode($cuerpo, false, 512, JSON_THROW_ON_ERROR)`.

## Validación en dos fases
1. **Validación de tipos**: Se comprueba que `title`, `artist`, `category`, `src` sean strings y `duration` sea un entero.
2. **Validación de valores**:
   - `title` y `artist`: no vacíos y longitud máxima de 80 caracteres.
   - `category`: perteneciente a `CATEGORIAS_CANCION`.
   - `duration`: valor entero entre 1 y 1800 segundos.
   - `src`: perteneciente a `FUENTES_AUDIO_ADMITIDAS`.

## Prevención del doble envío
- Al enviar el formulario, JavaScript activa una bandera `operacionEnCurso = true` y deshabilita el botón de envío.
- En la cláusula `finally`, el botón se reactiva, garantizando que un doble clic rápido del usuario no genere canciones duplicadas.
- Si la petición falla, los datos introducidos permanecen en el formulario para que el usuario pueda corregirlos.
