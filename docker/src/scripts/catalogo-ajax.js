/**
 * Gestión del catálogo musical mediante peticiones asíncronas (AJAX / Fetch)
 * Desenvolupament Web en Entorn Servidor - RA2
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Elementos del DOM
    const metaCsrf = document.querySelector('meta[name="csrf-token"]');
    const tokenCsrf = metaCsrf ? metaCsrf.getAttribute('content') : '';

    const areaMensajes = document.getElementById('mensaje');
    const estadoFormulario = document.getElementById('estado-formulario');
    const formulario = document.getElementById('formulario-cancion');
    const botonGuardar = document.getElementById('boton-guardar');
    const botonCancelar = document.getElementById('boton-cancelar');
    const cuerpoTabla = document.getElementById('cuerpo-tabla');

    // 2. Estado de la aplicación en JavaScript
    let cancionesActuales = [];
    let idEnEdicion = null;
    let operacionEnCurso = false;

    // 3. Funciones auxiliares de interfaz
    function mostrarMensaje(texto, esError = false) {
        areaMensajes.textContent = texto;
        areaMensajes.style.color = esError ? '#dc2626' : '#16a34a';
        areaMensajes.style.fontWeight = 'bold';
    }

    function limpiarMensaje() {
        areaMensajes.textContent = '';
    }

    function cambiarEstadoEspera(bloqueado) {
        operacionEnCurso = bloqueado;
        botonGuardar.disabled = bloqueado;
        if (botonCancelar) {
            botonCancelar.disabled = bloqueado;
        }

        const botonesAccion = cuerpoTabla.querySelectorAll('button');
        botonesAccion.forEach((btn) => {
            btn.disabled = bloqueado;
        });
    }

    function formatearDuracion(segundos) {
        const mins = Math.floor(segundos / 60);
        const segs = segundos % 60;
        return `${mins} min y ${segs} s (${segundos}s)`;
    }

    function salirModoEdicion() {
        idEnEdicion = null;
        formulario.reset();
        botonGuardar.textContent = 'Añadir canción';
        botonCancelar.style.display = 'none';
        estadoFormulario.textContent = '';
    }

    // 4. Renderizado seguro de la tabla con textContent (evita XSS)
    function renderizarCanciones(canciones) {
        cuerpoTabla.replaceChildren();

        if (!Array.isArray(canciones) || canciones.length === 0) {
            const filaVacia = document.createElement('tr');
            const celdaVacia = document.createElement('td');
            celdaVacia.colSpan = 5;
            celdaVacia.textContent = 'Todavía no hay canciones en el catálogo.';
            filaVacia.append(celdaVacia);
            cuerpoTabla.append(filaVacia);
            return;
        }

        canciones.forEach((cancion) => {
            const fila = document.createElement('tr');

            const celdaTitulo = document.createElement('td');
            celdaTitulo.textContent = cancion.title;

            const celdaArtista = document.createElement('td');
            celdaArtista.textContent = cancion.artist;

            const celdaCategoria = document.createElement('td');
            celdaCategoria.textContent = cancion.category;

            const celdaDuracion = document.createElement('td');
            celdaDuracion.textContent = formatearDuracion(cancion.duration);

            const celdaAcciones = document.createElement('td');

            const btnEditar = document.createElement('button');
            btnEditar.type = 'button';
            btnEditar.textContent = 'Editar';
            btnEditar.dataset.id = String(cancion.id);
            btnEditar.className = 'btn-editar';

            const btnEliminar = document.createElement('button');
            btnEliminar.type = 'button';
            btnEliminar.textContent = 'Eliminar';
            btnEliminar.dataset.id = String(cancion.id);
            btnEliminar.className = 'btn-eliminar';
            btnEliminar.style.marginLeft = '0.5rem';

            celdaAcciones.append(btnEditar, btnEliminar);
            fila.append(celdaTitulo, celdaArtista, celdaCategoria, celdaDuracion, celdaAcciones);
            cuerpoTabla.append(fila);
        });
    }

    // 5. Cargar canciones iniciales (Bloque 15)
    async function cargarCatalogo() {
        mostrarMensaje('Cargando catálogo…');
        cambiarEstadoEspera(true);

        try {
            const respuesta = await fetch('api/catalogo.php?action=list');
            const contenido = await respuesta.json();

            if (!respuesta.ok || contenido.ok !== true) {
                throw new Error(contenido.error || 'No se pudo consultar el catálogo.');
            }

            if (!Array.isArray(contenido.data)) {
                throw new Error('La respuesta recibida no contiene una lista válida.');
            }

            cancionesActuales = contenido.data;
            renderizarCanciones(cancionesActuales);
            limpiarMensaje();
        } catch (error) {
            mostrarMensaje(error.message || 'Error de conexión al cargar el catálogo.', true);
        } finally {
            cambiarEstadoEspera(false);
        }
    }

    // 6. Manejo del formulario: Alta o Edición (Bloques 16 y 17)
    formulario.addEventListener('submit', async (evento) => {
        evento.preventDefault();

        if (operacionEnCurso) {
            return;
        }

        if (!formulario.reportValidity()) {
            return;
        }

        const datosCancion = {
            title: formulario.elements.title.value.trim(),
            artist: formulario.elements.artist.value.trim(),
            category: formulario.elements.category.value,
            duration: Number(formulario.elements.duration.value),
            src: formulario.elements.src.value,
        };

        const esEdicion = idEnEdicion !== null;
        if (esEdicion) {
            datosCancion.id = idEnEdicion;
        }

        const accion = esEdicion ? 'update' : 'create';
        const url = `api/catalogo.php?action=${accion}`;

        mostrarMensaje(esEdicion ? 'Guardando cambios…' : 'Añadiendo canción…');
        cambiarEstadoEspera(true);

        try {
            const respuesta = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRF-Token': tokenCsrf,
                },
                body: JSON.stringify(datosCancion),
            });

            const contenido = await respuesta.json();

            if (!respuesta.ok || contenido.ok !== true) {
                throw new Error(contenido.error || 'No se pudo completar la operación.');
            }

            if (!Array.isArray(contenido.data)) {
                throw new Error('El servidor no devolvió una lista actualizada.');
            }

            cancionesActuales = contenido.data;
            renderizarCanciones(cancionesActuales);
            mostrarMensaje(esEdicion ? 'Cambios guardados con éxito.' : 'Canción añadida con éxito.');
            salirModoEdicion();
        } catch (error) {
            // Mantiene los datos en el formulario para permitir corregir
            mostrarMensaje(error.message || 'Error de conexión con el servidor.', true);
        } finally {
            cambiarEstadoEspera(false);
        }
    });

    // 7. Botón Cancelar edición (Bloque 17)
    botonCancelar.addEventListener('click', () => {
        salirModoEdicion();
        mostrarMensaje('Edición cancelada.');
    });

    // 8. Eventos delegados en la tabla para Editar y Eliminar (Bloques 17 y 18)
    cuerpoTabla.addEventListener('click', async (evento) => {
        const target = evento.target;

        // Caso: Editar
        if (target.classList.contains('btn-editar')) {
            const id = Number(target.dataset.id);
            const cancion = cancionesActuales.find((c) => c.id === id);

            if (!cancion) {
                mostrarMensaje('No se encontró la ficha seleccionada en memoria.', true);
                return;
            }

            idEnEdicion = cancion.id;
            formulario.elements.title.value = cancion.title;
            formulario.elements.artist.value = cancion.artist;
            formulario.elements.category.value = cancion.category;
            formulario.elements.duration.value = cancion.duration;
            formulario.elements.src.value = cancion.src;

            botonGuardar.textContent = 'Guardar cambios';
            botonCancelar.style.display = 'inline-block';
            estadoFormulario.textContent = `Editando: ${cancion.title}`;
            formulario.elements.title.focus();
            limpiarMensaje();
            return;
        }

        // Caso: Eliminar (Bloque 18)
        if (target.classList.contains('btn-eliminar')) {
            const id = Number(target.dataset.id);
            const cancion = cancionesActuales.find((c) => c.id === id);
            const titulo = cancion ? cancion.title : `ID ${id}`;

            const confirmacion = window.confirm(`¿Estás seguro de que deseas eliminar la canción "${titulo}"?`);
            if (!confirmacion) {
                return;
            }

            if (operacionEnCurso) {
                return;
            }

            mostrarMensaje('Eliminando canción…');
            cambiarEstadoEspera(true);

            try {
                const respuesta = await fetch('api/catalogo.php?action=delete', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRF-Token': tokenCsrf,
                    },
                    body: JSON.stringify({ id }),
                });

                const contenido = await respuesta.json();

                if (!respuesta.ok || contenido.ok !== true) {
                    throw new Error(contenido.error || 'No se pudo eliminar la canción.');
                }

                if (!Array.isArray(contenido.data)) {
                    throw new Error('El servidor no devolvió una lista actualizada.');
                }

                cancionesActuales = contenido.data;
                renderizarCanciones(cancionesActuales);

                // Si se estaba editando justo la canción eliminada, reiniciar el formulario
                if (idEnEdicion === id) {
                    salirModoEdicion();
                }

                mostrarMensaje('Canción eliminada con éxito.');
            } catch (error) {
                mostrarMensaje(error.message || 'Error de conexión al eliminar la canción.', true);
            } finally {
                cambiarEstadoEspera(false);
            }
        }
    });

    // 9. Arranque inicial
    cargarCatalogo();
});
