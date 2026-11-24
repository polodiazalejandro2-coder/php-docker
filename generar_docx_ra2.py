import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DIR = r"C:\server\asociacion-jukebox-php"
CAPTURAS = os.path.join(BASE_DIR, "docs", "capturas")
OUTPUT = os.path.join(BASE_DIR, "Informe_RA2_Jukebox_AJAX.docx")

doc = Document()
for s in doc.sections:
    s.top_margin = Inches(0.9)
    s.bottom_margin = Inches(0.9)
    s.left_margin = Inches(1.0)
    s.right_margin = Inches(1.0)
    
    footer = s.footer
    f_p = footer.paragraphs[0]
    f_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    f_run = f_p.add_run("DAW 2 — Desenvolupament Web en Entorn Servidor | Alejandro — Práctica RA2 Jukebox con AJAX")
    f_run.font.name = "Arial"
    f_run.font.size = Pt(8.5)
    f_run.font.color.rgb = RGBColor(148, 163, 184)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def titulo(text, size=20, color=RGBColor(15, 23, 42), space_before=0, space_after=6, bold=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(size)
    r.bold = bold
    r.font.color.rgb = color
    return p

def h1(text):
    return titulo(text, size=15, space_before=16, space_after=5)

def h2(text):
    return titulo(text, size=12, color=RGBColor(30, 41, 59), space_before=11, space_after=3)

def h3(text):
    return titulo(text, size=10.5, color=RGBColor(71, 85, 105), space_before=8, space_after=2)

def parrafo(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(30, 41, 59)
    return p

def codigo(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.line_spacing = 1.1
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(51, 65, 85)

def imagen(filename, caption):
    path = os.path.join(CAPTURAS, filename)
    if not os.path.exists(path):
        print(f"[WARN] No existe imagen: {path}")
        return
    pi = doc.add_paragraph()
    pi.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pi.paragraph_format.space_before = Pt(6)
    pi.paragraph_format.space_after = Pt(1)
    pi.add_run().add_picture(path, width=Inches(5.4))
    
    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_before = Pt(0)
    pc.paragraph_format.space_after = Pt(8)
    rc = pc.add_run(caption)
    rc.font.name = "Arial"
    rc.font.size = Pt(8.5)
    rc.italic = True
    rc.font.color.rgb = RGBColor(100, 116, 139)

def separador():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("─" * 70)
    r.font.size = Pt(6)
    r.font.color.rgb = RGBColor(220, 220, 220)

# ===================== PORTADA =====================
p_top = doc.add_paragraph()
p_top.paragraph_format.space_before = Pt(60)

titulo("INFORME DE PRÁCTICA ACUMULATIVA · RA2\nEL JUKEBOX CON AJAX (GESTIÓN SIN RECARGAS)", size=22, space_after=18)

info = [
    ("Alumno:", "Alejandro"),
    ("Módulo:", "0613 Desenvolupament Web en Entorn Servidor"),
    ("Ciclo formativo:", "DAW 2 (Desarrollo de Aplicaciones Web)"),
    ("Centro:", "Monlau Formació Professional"),
    ("Fecha:", "Noviembre 2026"),
]
for lbl, val in info:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(lbl + " ")
    r1.bold = True
    r1.font.name = "Arial"
    r1.font.size = Pt(10.5)
    r2 = p.add_run(val)
    r2.font.name = "Arial"
    r2.font.size = Pt(10.5)

doc.add_page_break()

# ===================== INTRODUCCIÓN =====================
h1("1. Introducción y encargo de la ampliación")
parrafo("En la entrega anterior de RA1 conseguimos tener el Jukebox musical funcionando en Docker: podíamos registrarnos, iniciar sesión, escuchar música y gestionar las canciones mediante un CRUD clásico. Sin embargo, cada vez que creábamos, editábamos o eliminábamos una canción, el navegador tenía que recargar la página entera, lo que hacía la experiencia un poco lenta y tosca.")
parrafo("El objetivo de esta segunda práctica (RA2, Bloques 13 al 20) es mejorar la gestión de la música sin recargas de página utilizando AJAX con la API nativa de JavaScript fetch(). Para ello, hemos creado una nueva pantalla privada (canciones-ajax.php) y una API en PHP (api/catalogo.php) que intercambia datos en formato JSON. Todo esto manteniendo intacto el CRUD clásico anterior para poder comparar los dos enfoques.")
separador()

# ===================== BLOQUE 13 =====================
h1("Bloque 13 – Preparar la ampliación")
parrafo("Lo primero que nos pide la práctica es no empezar de cero ni romper lo que ya teníamos en RA1:")
parrafo("1. Punto de recuperación: Hice un commit en Git para guardar el estado funcional de RA1:")
codigo('git add .\ngit commit -m "Entrega RA1 finalizada: Jukebox en Docker con CRUD clásico"')
parrafo("2. Servicios Docker: Continuamos trabajando en la carpeta docker/ con el entorno multiservicio en el puerto 8091. Levanté los contenedores con:")
codigo("cd docker\ndocker compose up -d\ndocker compose ps")
parrafo("3. Estructura añadida: Creamos los archivos nuevos sin tocar los existentes:")
parrafo("• canciones-ajax.php: la nueva página privada con la tabla dinámica.")
parrafo("• api/catalogo.php: la nueva API REST en PHP.")
parrafo("• scripts/catalogo-ajax.js: el script cliente que hace los fetch y actualiza el DOM.")
parrafo("• Los archivos de datos siguen en /var/www/data/ (canciones.json y usuarios.json) protegidos fuera de la carpeta pública src/.")
imagen("b13_01_navegador_entorno_8091.png", "Figura 1 — Entorno en puerto 8091 con enlaces a gestión clásica y gestión con AJAX")
separador()

# ===================== BLOQUE 14 =====================
h1("Bloque 14 – Entender la nueva petición y acordar el contrato")
parrafo("Antes de programar, era fundamental entender cómo viaja la información entre el navegador y el servidor. En el CRUD clásico enviábamos un formulario tradicional que recargaba el documento. Ahora con AJAX el flujo es:")
parrafo("Acción del usuario ➔ JavaScript (fetch) ➔ API PHP ➔ Lectura/Escritura en canciones.json ➔ Respuesta JSON ➔ JavaScript actualiza la tabla en pantalla")
imagen("b14_01_diagrama_flujo_ajax.png", "Figura 2 — Diagrama de flujo de peticiones AJAX y separación de responsabilidades")
parrafo("Dos endpoints con responsabilidades distintas:")
parrafo("• api/canciones.php: Sigue devolviendo la lista plana que necesita el reproductor musical de la home (songs[i].src). No se toca para no romper el reproductor.")
parrafo("• api/catalogo.php: Es la nueva API de gestión administrativa. Devuelve siempre un objeto con ok: true y los datos actualizados en data, o ok: false y el mensaje en error.")
parrafo("El contrato explícito de la API:")
parrafo("• GET api/catalogo.php?action=list: Consulta el catálogo. Responde 200 OK y { ok: true, data: [...] }.")
parrafo("• POST api/catalogo.php?action=create: Añade una canción con los datos en el cuerpo JSON. Responde 201 Created y la lista nueva.")
parrafo("• POST api/catalogo.php?action=update: Modifica una canción enviando su id y los campos actualizados. Responde 200 OK.")
parrafo("• POST api/catalogo.php?action=delete: Elimina una canción enviando su id. Responde 200 OK.")
parrafo("Y para los fallos, usamos códigos HTTP estándar en lugar de devolver siempre 200: 400 (JSON mal escrito), 401 (sin sesión), 403 (token CSRF incorrecto), 404 (canción no existe), 405 (método no permitido), 415 (no es application/json) y 422 (datos inválidos).")
separador()

# ===================== BLOQUE 15 =====================
h1("Bloque 15 – Consultar desde PHP y mostrar una tabla fiable")
parrafo("1. El endpoint en PHP (api/catalogo.php): Comprueba primero la sesión. Si no hay usuario logueado, responde con 401 Unauthorized en JSON, sin redirigir a login.php ni escupir HTML (porque si devolviéramos HTML, response.json() en JavaScript daría un error de parseo):")
codigo("if (!isset($_SESSION['usuario_id']) || !is_int($_SESSION['usuario_id'])) {\n    responderJson(401, ['ok' => false, 'error' => 'Debes iniciar sesión.']);\n}\n\nif ($action === 'list') {\n    if ($metodo !== 'GET') {\n        responderJson(405, ['ok' => false, 'error' => 'Método no permitido.'], ['Allow' => 'GET']);\n    }\n    $canciones = leerCancionesJson();\n    responderJson(200, ['ok' => true, 'data' => array_values($canciones)]);\n}")
parrafo("2. Petición en JavaScript con fetch() y async/await: En catalogo-ajax.js usamos una función asíncrona con try / catch / finally para consultar los datos y gestionar el estado visual:")
codigo("async function cargarCatalogo() {\n    mostrarMensaje('Cargando catálogo…');\n    cambiarEstadoEspera(true);\n    try {\n        const respuesta = await fetch('api/catalogo.php?action=list');\n        const contenido = await respuesta.json();\n        if (!respuesta.ok || contenido.ok !== true) {\n            throw new Error(contenido.error || 'No se pudo consultar el catálogo.');\n        }\n        cancionesActuales = contenido.data;\n        renderizarCanciones(cancionesActuales);\n        limpiarMensaje();\n    } catch (error) {\n        mostrarMensaje(error.message, true);\n    } finally {\n        cambiarEstadoEspera(false);\n    }\n}")
parrafo("3. Pintar la tabla de forma segura (prevención de XSS): Para dibujar la tabla, vaciamos el tbody con replaceChildren() y asignamos los datos usando textContent, nunca innerHTML concatenando cadenas. De esta forma, si un título contiene caracteres como <script> o <b>, se muestran como texto plano y no se ejecutan.")
imagen("b15_01_navegador_tabla_inicial.png", "Figura 3 — Tabla de canciones cargada con AJAX y acciones por fila")
imagen("b15_02_devtools_network_list_200.png", "Figura 4 — Comprobación en DevTools Network de la petición GET list 200 OK")
separador()

# ===================== BLOQUE 16 =====================
h1("Bloque 16 – Alta segura con JSON y protección CSRF")
parrafo("En el alta teníamos dos retos importantes: recibir un cuerpo JSON en PHP y proteger la petición contra ataques CSRF:")
parrafo("1. El token CSRF en una etiqueta <meta>: En canciones-ajax.php publicamos el token de la sesión en el <head>:")
codigo('<meta name="csrf-token" content="<?= escapar(tokenCsrf()) ?>">')
parrafo("En JavaScript leemos esa meta y la metemos en la cabecera X-CSRF-Token. En PHP la comparamos con hash_equals() y devolvemos 403 Forbidden si falta o no coincide.")
parrafo("2. Leer JSON con php://input: Como enviamos application/json, PHP no rellena $_POST. Tenemos que leer el flujo crudo con file_get_contents('php://input') y decodificarlo:")
codigo("$cuerpo = file_get_contents('php://input');\n$objeto = json_decode($cuerpo, false, 512, JSON_THROW_ON_ERROR);\n$datos = get_object_vars($objeto);")
parrafo("3. Validación y protección contra el doble clic: Validamos tipos y valores en servidor (título y artista <= 80 caracteres, duración entre 1 y 1800, audio de la lista blanca). Además, JavaScript deshabilita el botón mientras espera respuesta para evitar duplicados si el usuario hace doble clic.")
imagen("b16_01_navegador_formulario_alta.png", "Figura 5 — Formulario de alta de nueva canción completado")
imagen("b16_02_devtools_network_create_201.png", "Figura 6 — Inspección en Network de la petición POST create 201 Created")
separador()

# ===================== BLOQUE 17 =====================
h1("Bloque 17 – Editar la canción elegida")
parrafo("Para editar reutilizamos el mismo formulario pero cambiando su comportamiento:")
parrafo("1. Al hacer clic en 'Editar', leemos el id del botón (boton.dataset.id) y buscamos la canción en memoria con cancionesActuales.find(c => c.id === id).")
parrafo("2. Rellenamos los campos del formulario con los valores de la canción y guardamos su id en la variable idEnEdicion.")
parrafo("3. El botón cambia a 'Guardar cambios', aparece un botón 'Cancelar edición' y se pone el foco en el campo de título.")
parrafo("4. Si el usuario pulsa 'Cancelar edición', el formulario se limpia y vuelve a modo alta sin hacer ninguna petición al servidor.")
parrafo("5. Si guarda, se envía un POST a api/catalogo.php?action=update con el id en el JSON.")
parrafo("6. En PHP, buscamos la canción por id dentro del archivo bloqueado, actualizamos sus datos manteniendo su mismo id y guardamos. Si la canción ya no estuviera, la API devuelve un 404 Not Found.")
imagen("b17_01_navegador_modo_edicion.png", "Figura 7 — Modo edición activado con botón Guardar cambios y Cancelar")
separador()

# ===================== BLOQUE 18 =====================
h1("Bloque 18 – Eliminar sin confundir fichas")
parrafo("Para eliminar:")
parrafo("1. Al pulsar 'Eliminar', mostramos un aviso de confirmación con window.confirm: ¿Estás seguro de que deseas eliminar la canción \"...\"? Si el usuario cancela, no se envía nada.")
parrafo("2. Si confirma, se envía un POST a api/catalogo.php?action=delete con { id: id }.")
parrafo("3. En PHP se filtra el array quitando esa canción y se reordena con array_values($canciones) para que las claves del array sean consecutivas, pero los id de las canciones restantes NO se renumeran.")
parrafo("4. Tampoco se borra el archivo .mp3 físico del disco, solo la ficha del catálogo.")
imagen("b18_01_navegador_confirmar_eliminacion.png", "Figura 8 — Diálogo de confirmación antes de eliminar una canción")
separador()

# ===================== BLOQUE 19 =====================
h1("Bloque 19 – Integración y pruebas de límites y fallos")
parrafo("1. Comprobación cruzada entre interfaces: Verificamos que tanto el CRUD clásico como el CRUD con AJAX acceden exactamente al mismo archivo /var/www/data/canciones.json. Una canción añadida desde AJAX aparece en el CRUD clásico inmediatamente, y viceversa.")
imagen("b19_01_navegador_sincronizacion_clasico.png", "Figura 9 — Comprobación del catálogo clásico reflejando los cambios de AJAX")
parrafo("2. Tabla de pruebas de errores y límites: En lugar de conformarnos con que 'en el caso feliz funciona', probamos todos los errores del contrato:")
parrafo("• Consulta sin sesión: 401 Unauthorized en JSON.")
parrafo("• Petición sin CSRF: 403 Forbidden.")
parrafo("• Método incorrecto (GET para create): 405 Method Not Allowed con cabecera Allow: POST.")
parrafo("• Tipo no JSON (text/plain): 415 Unsupported Media Type.")
parrafo("• JSON roto / sintaxis inválida: 400 Bad Request.")
parrafo("• Duración negativa: 422 Unprocessable Entity.")
parrafo("• ID inexistente: 404 Not Found.")
parrafo("• Doble clic en guardar: solo se procesa una petición.")
parrafo("• Modo Offline en DevTools: muestra mensaje claro en pantalla sin romperse.")
imagen("b19_02_devtools_red_pruebas_fallos.png", "Figura 10 — Batería de pruebas de fallos y respuestas HTTP en DevTools")
separador()

# ===================== BLOQUE 20 =====================
h1("Bloque 20 – Entrega, preguntas clave y autoevaluación")
h2("Respuestas a las preguntas de defensa del examen:")
parrafo("1. ¿Dónde se ejecuta PHP y dónde JavaScript?")
parrafo("PHP se ejecuta en el servidor (dentro del contenedor Docker), donde tiene acceso directo a los archivos privados y a las sesiones. JavaScript se ejecuta en el navegador del usuario (cliente), donde gestiona la interacción visual y las llamadas a la red con fetch.")

parrafo("2. ¿Qué hace await?")
parrafo("await espera a que una promesa se resuelva (por ejemplo, la respuesta de red de fetch o la lectura del cuerpo JSON con response.json()) sin congelar el navegador. Solo se puede usar dentro de funciones declaradas con async.")

parrafo("3. ¿Por qué response.ok no es lo mismo que contenido.ok?")
parrafo("response.ok indica que el servidor respondió con un código HTTP entre 200 y 299. contenido.ok es un campo booleano que inventamos nosotros en nuestro JSON para avisar a JavaScript de si la operación de catálogo fue correcta o no.")

parrafo("4. ¿Por qué se valida de nuevo en el servidor si ya valida el cliente?")
parrafo("Porque la validación en HTML5 o JavaScript se puede saltar muy fácilmente (con Postman, curl o desactivando JavaScript en el navegador). El servidor nunca debe confiar en lo que le envían desde fuera: la validación en PHP es la única que garantiza la seguridad.")

parrafo("5. ¿Qué diferencia hay entre la cookie de sesión y el token CSRF?")
parrafo("La cookie de sesión identifica quién es el usuario que navega. Pero como el navegador la envía automáticamente en todas las peticiones, un atacante desde otra web podría engañar al navegador para que haga peticiones en su nombre. El token CSRF es un valor secreto que solo conoce nuestra página y que el navegador no envía automáticamente; por eso demuestra que la petición viene de nuestro formulario legítimo.")

parrafo("6. ¿Por qué el ID de una canción no es su número de fila?")
parrafo("Porque si borras la fila 2, la fila 3 pasa a ser la 2. Si usáramos el número de fila, acabaríamos editando o borrando canciones que no tocan. El id es un número único que nunca cambia mientras la canción exista.")

imagen("b20_01_matriz_aceptacion_ra2.png", "Figura 11 — Matriz de aceptación y cobertura de requisitos de RA2")
separador()

# ===================== CONCLUSIONES =====================
h1("Conclusiones personales del estudiante")
parrafo("Esta segunda parte de la práctica me ha parecido muy útil porque es exactamente como funcionan las páginas web modernas. Al principio me costó un poco entender por qué file_get_contents('php://input') era necesario en lugar del típico $_POST, y también cómo pasar el token CSRF por la cabecera X-CSRF-Token. Pero una vez implementado, ver cómo la tabla se actualiza al instante sin parpadeos ni recargas de página deja una aplicación mucho más profesional.")
parrafo("Todos los requisitos de los bloques 13 al 20 han sido completados, probados y documentados satisfactoriamente.")

doc.save(OUTPUT)
print(f"Informe RA2 guardado con éxito en: {OUTPUT}")
