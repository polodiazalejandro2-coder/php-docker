<?php

require_once __DIR__ . '/lib/acceso.php';
require_once __DIR__ . '/lib/canciones.php';
require_once __DIR__ . '/lib/vista.php';

$metaCsrf = '<meta name="csrf-token" content="' . escapar(tokenCsrf()) . '">';
iniciarPagina('Gestión del catálogo con AJAX', $metaCsrf);
?>
<nav>
    <a href="home.php">Inicio / Reproductor</a>
    <a href="canciones.php">Gestión clásica (con recarga)</a>
</nav>

<div id="mensaje" role="status" aria-live="polite"></div>

<section aria-labelledby="form-title">
    <h2 id="form-title">Añadir o editar canción</h2>
    <p id="estado-formulario" aria-live="polite"></p>
    <form id="formulario-cancion">
        <label for="title">Título</label>
        <input id="title" name="title" type="text" maxlength="80" required>

        <label for="artist">Artista</label>
        <input id="artist" name="artist" type="text" maxlength="80" required>

        <label for="category">Categoría</label>
        <select id="category" name="category" required>
            <option value="">Selecciona una categoría</option>
            <?php foreach (CATEGORIAS_CANCION as $cat) { ?>
                <option value="<?= escapar($cat) ?>"><?= escapar($cat) ?></option>
            <?php } ?>
        </select>

        <label for="duration">Duración (segundos)</label>
        <input id="duration" name="duration" type="number" min="1" max="1800" step="1" required>

        <label for="src">Audio</label>
        <select id="src" name="src" required>
            <option value="">Selecciona un archivo</option>
            <?php foreach (FUENTES_AUDIO_ADMITIDAS as $audio) { ?>
                <option value="<?= escapar($audio) ?>"><?= escapar(basename($audio)) ?></option>
            <?php } ?>
        </select>

        <div>
            <button id="boton-guardar" type="submit">Añadir canción</button>
            <button id="boton-cancelar" type="button" style="display: none;">Cancelar edición</button>
        </div>
    </form>
</section>

<section aria-labelledby="tabla-title">
    <h2 id="tabla-title">Canciones en el catálogo</h2>
    <table>
        <thead>
            <tr>
                <th scope="col">Título</th>
                <th scope="col">Artista</th>
                <th scope="col">Categoría</th>
                <th scope="col">Duración</th>
                <th scope="col">Acciones</th>
            </tr>
        </thead>
        <tbody id="cuerpo-tabla">
            <tr>
                <td colspan="5">Cargando canciones…</td>
            </tr>
        </tbody>
    </table>
</section>

<form method="post" action="logout.php">
    <input type="hidden" name="csrf" value="<?= escapar(tokenCsrf()) ?>">
    <button type="submit">Cerrar sesión</button>
</form>

<script src="scripts/catalogo-ajax.js" defer></script>
<?php finalizarPagina(); ?>
