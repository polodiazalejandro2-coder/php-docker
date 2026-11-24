<?php

require_once __DIR__ . '/../lib/sesion.php';
require_once __DIR__ . '/../lib/canciones.php';
require_once __DIR__ . '/../lib/almacen-json.php';
require_once __DIR__ . '/../lib/vista.php';

function responderJson(int $status, array $payload, array $headers = []): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    foreach ($headers as $nombre => $valor) {
        header($nombre . ': ' . $valor);
    }
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
    exit;
}

// 1. Comprobación de autenticación
if (
    !isset($_SESSION['usuario_id'])
    || !is_int($_SESSION['usuario_id'])
    || $_SESSION['usuario_id'] < 1
) {
    responderJson(401, ['ok' => false, 'error' => 'Debes iniciar sesión.']);
}

// 2. Comprobación de acción permitida
$action = $_GET['action'] ?? 'list';
if (!is_string($action) || !in_array($action, ['list', 'create', 'update', 'delete'], true)) {
    responderJson(400, ['ok' => false, 'error' => 'Acción no permitida o desconocida.']);
}

$metodo = $_SERVER['REQUEST_METHOD'] ?? 'GET';

// 3. Comprobación de método HTTP según la acción
if ($action === 'list') {
    if ($metodo !== 'GET') {
        responderJson(405, ['ok' => false, 'error' => 'Método no permitido para consultar.'], ['Allow' => 'GET']);
    }

    try {
        $canciones = leerCancionesJson();
        responderJson(200, [
            'ok' => true,
            'data' => array_values($canciones),
        ]);
    } catch (Throwable $error) {
        registrarErrorAplicacion('Listing songs in catalogo API', $error);
        responderJson(500, ['ok' => false, 'error' => 'No se puede leer o guardar el catálogo.']);
    }
}

// Para las operaciones de modificación (create, update, delete) se exige POST
if ($metodo !== 'POST') {
    responderJson(405, ['ok' => false, 'error' => 'Método no permitido para esta acción.'], ['Allow' => 'POST']);
}

// 4. Verificación de token CSRF en cabecera
$tokenRecibido = $_SERVER['HTTP_X_CSRF_TOKEN'] ?? null;
if (!is_string($tokenRecibido) || !csrfValido($tokenRecibido)) {
    responderJson(403, ['ok' => false, 'error' => 'Token de protección ausente o incorrecto.']);
}

// 5. Verificación de Content-Type
$contentType = $_SERVER['CONTENT_TYPE'] ?? '';
if (stripos($contentType, 'application/json') === false) {
    responderJson(415, ['ok' => false, 'error' => 'El cuerpo debe enviarse como application/json.'], ['Allow' => 'POST']);
}

// 6. Lectura y decodificación del cuerpo JSON
$cuerpo = file_get_contents('php://input');
if ($cuerpo === false || trim($cuerpo) === '') {
    responderJson(400, ['ok' => false, 'error' => 'JSON mal escrito o cuerpo vacío.']);
}

try {
    $objeto = json_decode($cuerpo, false, 512, JSON_THROW_ON_ERROR);
} catch (JsonException) {
    responderJson(400, ['ok' => false, 'error' => 'JSON mal escrito o con sintaxis inválida.']);
}

if (!is_object($objeto)) {
    responderJson(400, ['ok' => false, 'error' => 'Se esperaba un objeto JSON en el cuerpo.']);
}

$datos = get_object_vars($objeto);

// 7. Ejecución de operaciones de modificación
if ($action === 'create') {
    // Validar tipos
    if (
        !isset($datos['title'], $datos['artist'], $datos['category'], $datos['duration'], $datos['src'])
        || !is_string($datos['title'])
        || !is_string($datos['artist'])
        || !is_string($datos['category'])
        || !is_string($datos['src'])
        || (!is_int($datos['duration']) && (!is_numeric($datos['duration']) || (int) $datos['duration'] != $datos['duration']))
    ) {
        responderJson(422, ['ok' => false, 'error' => 'Campos obligatorios ausentes o con tipo incorrecto.']);
    }

    $title = trim($datos['title']);
    $artist = trim($datos['artist']);
    $category = $datos['category'];
    $duration = (int) $datos['duration'];
    $src = $datos['src'];

    if ($title === '' || contarCaracteres($title) > 80) {
        responderJson(422, ['ok' => false, 'error' => 'El título es obligatorio y no puede superar 80 caracteres.']);
    }
    if ($artist === '' || contarCaracteres($artist) > 80) {
        responderJson(422, ['ok' => false, 'error' => 'El artista es obligatorio y no puede superar 80 caracteres.']);
    }
    if (!in_array($category, CATEGORIAS_CANCION, true)) {
        responderJson(422, ['ok' => false, 'error' => 'Selecciona una categoría válida.']);
    }
    if ($duration < 1 || $duration > 1800) {
        responderJson(422, ['ok' => false, 'error' => 'La duración debe ser un entero entre 1 y 1800 segundos.']);
    }
    if (!in_array($src, FUENTES_AUDIO_ADMITIDAS, true)) {
        responderJson(422, ['ok' => false, 'error' => 'Selecciona un archivo de audio admitido.']);
    }

    $catalogoActualizado = [];
    try {
        actualizarCancionesJson(static function (array &$canciones) use ($title, $artist, $category, $duration, $src, &$catalogoActualizado): bool {
            $canciones[] = [
                'id' => siguienteId($canciones),
                'title' => $title,
                'artist' => $artist,
                'category' => $category,
                'duration' => $duration,
                'src' => $src,
            ];
            $catalogoActualizado = array_values($canciones);
            return true;
        });

        responderJson(201, [
            'ok' => true,
            'data' => $catalogoActualizado,
        ]);
    } catch (Throwable $error) {
        registrarErrorAplicacion('Creating song in catalogo API', $error);
        responderJson(500, ['ok' => false, 'error' => 'No se puede leer o guardar el catálogo.']);
    }
}

if ($action === 'update') {
    if (!isset($datos['id']) || (!is_int($datos['id']) && (!is_numeric($datos['id']) || (int) $datos['id'] != $datos['id']))) {
        responderJson(422, ['ok' => false, 'error' => 'El identificador de la canción debe ser un entero positivo.']);
    }
    $id = (int) $datos['id'];
    if ($id < 1) {
        responderJson(422, ['ok' => false, 'error' => 'El identificador de la canción debe ser mayor a cero.']);
    }

    if (
        !isset($datos['title'], $datos['artist'], $datos['category'], $datos['duration'], $datos['src'])
        || !is_string($datos['title'])
        || !is_string($datos['artist'])
        || !is_string($datos['category'])
        || !is_string($datos['src'])
        || (!is_int($datos['duration']) && (!is_numeric($datos['duration']) || (int) $datos['duration'] != $datos['duration']))
    ) {
        responderJson(422, ['ok' => false, 'error' => 'Campos obligatorios ausentes o con tipo incorrecto.']);
    }

    $title = trim($datos['title']);
    $artist = trim($datos['artist']);
    $category = $datos['category'];
    $duration = (int) $datos['duration'];
    $src = $datos['src'];

    if ($title === '' || contarCaracteres($title) > 80) {
        responderJson(422, ['ok' => false, 'error' => 'El título es obligatorio y no puede superar 80 caracteres.']);
    }
    if ($artist === '' || contarCaracteres($artist) > 80) {
        responderJson(422, ['ok' => false, 'error' => 'El artista es obligatorio y no puede superar 80 caracteres.']);
    }
    if (!in_array($category, CATEGORIAS_CANCION, true)) {
        responderJson(422, ['ok' => false, 'error' => 'Selecciona una categoría válida.']);
    }
    if ($duration < 1 || $duration > 1800) {
        responderJson(422, ['ok' => false, 'error' => 'La duración debe ser un entero entre 1 y 1800 segundos.']);
    }
    if (!in_array($src, FUENTES_AUDIO_ADMITIDAS, true)) {
        responderJson(422, ['ok' => false, 'error' => 'Selecciona un archivo de audio admitido.']);
    }

    $encontrada = false;
    $catalogoActualizado = [];
    try {
        actualizarCancionesJson(static function (array &$canciones) use ($id, $title, $artist, $category, $duration, $src, &$encontrada, &$catalogoActualizado): bool {
            foreach ($canciones as &$cancion) {
                if ($cancion['id'] === $id) {
                    $cancion['title'] = $title;
                    $cancion['artist'] = $artist;
                    $cancion['category'] = $category;
                    $cancion['duration'] = $duration;
                    $cancion['src'] = $src;
                    $encontrada = true;
                    $catalogoActualizado = array_values($canciones);
                    return true;
                }
            }
            return false;
        });

        if (!$encontrada) {
            responderJson(404, ['ok' => false, 'error' => 'La canción no existe.']);
        }

        responderJson(200, [
            'ok' => true,
            'data' => $catalogoActualizado,
        ]);
    } catch (Throwable $error) {
        registrarErrorAplicacion('Updating song in catalogo API', $error);
        responderJson(500, ['ok' => false, 'error' => 'No se puede leer o guardar el catálogo.']);
    }
}

if ($action === 'delete') {
    if (!isset($datos['id']) || (!is_int($datos['id']) && (!is_numeric($datos['id']) || (int) $datos['id'] != $datos['id']))) {
        responderJson(422, ['ok' => false, 'error' => 'El identificador de la canción debe ser un entero positivo.']);
    }
    $id = (int) $datos['id'];
    if ($id < 1) {
        responderJson(422, ['ok' => false, 'error' => 'El identificador de la canción debe ser mayor a cero.']);
    }

    $encontrada = false;
    $catalogoActualizado = [];
    try {
        actualizarCancionesJson(static function (array &$canciones) use ($id, &$encontrada, &$catalogoActualizado): bool {
            $totalInicial = count($canciones);
            $canciones = array_values(array_filter(
                $canciones,
                static fn (array $c): bool => $c['id'] !== $id
            ));
            if (count($canciones) < $totalInicial) {
                $encontrada = true;
                $catalogoActualizado = $canciones;
                return true;
            }
            return false;
        });

        if (!$encontrada) {
            responderJson(404, ['ok' => false, 'error' => 'La canción no existe.']);
        }

        responderJson(200, [
            'ok' => true,
            'data' => $catalogoActualizado,
        ]);
    } catch (Throwable $error) {
        registrarErrorAplicacion('Deleting song in catalogo API', $error);
        responderJson(500, ['ok' => false, 'error' => 'No se puede leer o guardar el catálogo.']);
    }
}
