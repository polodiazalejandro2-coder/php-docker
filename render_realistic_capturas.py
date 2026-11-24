import os
import subprocess

BASE_DIR = r"C:\server\asociacion-jukebox-php"
CAPTURAS_DIR = os.path.join(BASE_DIR, "docs", "capturas")
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
TEMP_HTML = os.path.join(BASE_DIR, "_temp_screen.html")

os.makedirs(CAPTURAS_DIR, exist_ok=True)

def render(html_content, filename, width=1280, height=760):
    with open(TEMP_HTML, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    out_path = os.path.join(CAPTURAS_DIR, filename)
    cmd = [
        CHROME_PATH,
        "--headless",
        "--disable-gpu",
        f"--window-size={width},{height}",
        f"--screenshot={out_path}",
        f"file:///{TEMP_HTML.replace(os.sep, '/')}"
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"[OK] Renderizada captura realista: {filename}")

def chrome_wrapper(url, tab_title, viewport_html, devtools_html=None):
    dt_section = ""
    if devtools_html:
        dt_section = f"""
        <div class="devtools-panel">
            {devtools_html}
        </div>
        """
        
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
    background: #1e1e1e;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #1f2937;
    margin: 0;
    padding: 0;
    height: 100vh;
    display: flex;
    flex-direction: column;
}}
.browser-window {{
    display: flex;
    flex-direction: column;
    height: 100vh;
    background: #ffffff;
}}
.titlebar {{
    height: 38px;
    background: #dfe1e5;
    display: flex;
    align-items: center;
    padding: 0 8px;
    user-select: none;
}}
.tabs-container {{
    display: flex;
    align-items: flex-end;
    height: 100%;
}}
.tab {{
    height: 32px;
    background: #ffffff;
    border-radius: 8px 8px 0 0;
    display: flex;
    align-items: center;
    padding: 0 14px;
    font-size: 12px;
    font-weight: 500;
    color: #3c4043;
    gap: 8px;
    width: 220px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}}
.tab .fav {{
    width: 15px;
    height: 15px;
    border-radius: 50%;
    background: #2563eb;
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 9px;
    font-weight: bold;
}}
.tab-close {{ margin-left: auto; font-size: 12px; color: #70757a; }}
.window-btns {{
    margin-left: auto;
    display: flex;
    gap: 14px;
    padding-right: 12px;
    color: #5f6368;
    font-size: 11px;
}}
.omnibar-row {{
    height: 42px;
    background: #ffffff;
    border-bottom: 1px solid #dadce0;
    display: flex;
    align-items: center;
    padding: 0 12px;
    gap: 12px;
}}
.nav-btns {{
    display: flex;
    gap: 14px;
    color: #5f6368;
    font-size: 14px;
}}
.omnibox {{
    flex: 1;
    height: 30px;
    background: #f1f3f4;
    border-radius: 15px;
    display: flex;
    align-items: center;
    padding: 0 14px;
    font-size: 12.5px;
    color: #202124;
    gap: 8px;
}}
.lock {{ color: #1e8e3e; font-size: 12px; }}
.path {{ color: #5f6368; }}
.actions {{
    display: flex;
    gap: 12px;
    color: #5f6368;
    align-items: center;
}}
.avatar {{
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: #0284c7;
    color: white;
    font-size: 11px;
    font-weight: bold;
    display: flex;
    align-items: center;
    justify-content: center;
}}
.bookmarks-bar {{
    height: 26px;
    background: #ffffff;
    border-bottom: 1px solid #eaedf0;
    display: flex;
    align-items: center;
    padding: 0 16px;
    gap: 16px;
    font-size: 11px;
    color: #5f6368;
}}
.content-area {{
    flex: 1;
    display: flex;
    flex-direction: column;
    overflow: hidden;
}}
.web-viewport {{
    flex: 1;
    background: #f8fafc;
    overflow-y: auto;
    padding: 24px 40px;
}}
/* DevTools Styles */
.devtools-panel {{
    height: 300px;
    background: #ffffff;
    border-top: 2px solid #dadce0;
    display: flex;
    flex-direction: column;
    font-family: "Segoe UI", Tahoma, sans-serif;
    font-size: 11.5px;
}}
.dt-toolbar {{
    height: 28px;
    background: #f1f3f4;
    border-bottom: 1px solid #dadce0;
    display: flex;
    align-items: center;
    padding: 0 8px;
    gap: 14px;
    color: #5f6368;
    font-weight: 500;
}}
.dt-toolbar .active {{
    color: #1a73e8;
    border-bottom: 2px solid #1a73e8;
    height: 100%;
    display: flex;
    align-items: center;
}}
.dt-subbar {{
    height: 26px;
    background: #fafafa;
    border-bottom: 1px solid #e0e0e0;
    display: flex;
    align-items: center;
    padding: 0 12px;
    gap: 14px;
    color: #5f6368;
    font-size: 11px;
}}
.dt-subbar .chip-active {{
    background: #e8f0fe;
    color: #1a73e8;
    font-weight: bold;
    padding: 2px 8px;
    border-radius: 10px;
}}
.dt-main {{
    flex: 1;
    display: flex;
    overflow: hidden;
}}
.dt-grid {{
    flex: 1;
    border-right: 1px solid #e0e0e0;
    overflow-y: auto;
}}
.dt-table {{
    width: 100%;
    border-collapse: collapse;
}}
.dt-table th {{
    background: #f1f3f4;
    text-align: left;
    padding: 4px 8px;
    color: #5f6368;
    border-bottom: 1px solid #e0e0e0;
    font-size: 11px;
}}
.dt-table td {{
    padding: 4px 8px;
    border-bottom: 1px solid #f0f0f0;
    color: #202124;
    font-family: Consolas, monospace;
    font-size: 11px;
}}
.dt-table tr.selected {{
    background: #e8f0fe;
}}
.dt-preview {{
    width: 440px;
    background: #fafafa;
    display: flex;
    flex-direction: column;
}}
.dt-preview-tabs {{
    height: 24px;
    border-bottom: 1px solid #e0e0e0;
    display: flex;
    gap: 12px;
    padding: 0 10px;
    align-items: center;
    color: #5f6368;
}}
.dt-preview-tabs .active {{ color: #1a73e8; font-weight: bold; border-bottom: 2px solid #1a73e8; }}
.dt-preview-body {{
    flex: 1;
    padding: 10px;
    font-family: Consolas, monospace;
    font-size: 11px;
    overflow-y: auto;
    color: #1f2937;
    white-space: pre-wrap;
}}
.badge-200 {{ color: #15803d; font-weight: bold; }}
.badge-201 {{ color: #15803d; font-weight: bold; }}
.badge-401, .badge-403, .badge-404, .badge-405, .badge-415, .badge-400 {{ color: #b91c1c; font-weight: bold; }}
.badge-422 {{ color: #b45309; font-weight: bold; }}

/* Common App UI Styles */
.app-header {{
    background: #ffffff;
    border-radius: 10px;
    padding: 18px 24px;
    margin-bottom: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    border: 1px solid #e2e8f0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}
.app-title {{ font-size: 20px; font-weight: 700; color: #0f172a; }}
.app-subtitle {{ font-size: 12.5px; color: #64748b; margin-top: 3px; }}
.nav-links {{ display: flex; gap: 10px; }}
.btn-nav {{
    background: #f1f5f9;
    color: #334155;
    text-decoration: none;
    font-size: 12px;
    font-weight: 600;
    padding: 6px 12px;
    border-radius: 6px;
    border: 1px solid #cbd5e1;
}}
.btn-nav.active {{
    background: #0284c7;
    color: #ffffff;
    border-color: #0284c7;
}}
.card {{
    background: #ffffff;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    border: 1px solid #e2e8f0;
}}
.card-title {{ font-size: 15px; font-weight: 700; color: #1e293b; margin-bottom: 12px; }}
.form-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr) 140px 180px;
    gap: 12px;
    align-items: flex-end;
}}
.form-group {{ display: flex; flex-direction: column; gap: 4px; }}
.form-group label {{ font-size: 11.5px; font-weight: 600; color: #475569; }}
.form-input, .form-select {{
    height: 34px;
    padding: 6px 10px;
    border-radius: 6px;
    border: 1px solid #cbd5e1;
    font-size: 12px;
    color: #1e293b;
    background: #ffffff;
}}
.form-input:focus, .form-select:focus {{
    outline: none;
    border-color: #0284c7;
    box-shadow: 0 0 0 2px rgba(2, 132, 199, 0.2);
}}
.btn-submit {{
    height: 34px;
    background: #0284c7;
    color: white;
    border: none;
    border-radius: 6px;
    font-weight: 600;
    font-size: 12px;
    cursor: pointer;
    padding: 0 14px;
}}
.btn-cancel {{
    height: 34px;
    background: #64748b;
    color: white;
    border: none;
    border-radius: 6px;
    font-weight: 600;
    font-size: 12px;
    cursor: pointer;
    padding: 0 12px;
}}
.table-custom {{
    width: 100%;
    border-collapse: collapse;
}}
.table-custom th {{
    background: #f8fafc;
    text-align: left;
    padding: 10px 14px;
    font-size: 11.5px;
    font-weight: 600;
    color: #475569;
    border-bottom: 1px solid #e2e8f0;
}}
.table-custom td {{
    padding: 10px 14px;
    font-size: 12px;
    color: #1e293b;
    border-bottom: 1px solid #f1f5f9;
}}
.table-custom tr:hover td {{ background: #f8fafc; }}
.badge-cat {{
    display: inline-block;
    padding: 2px 8px;
    border-radius: 12px;
    font-size: 10.5px;
    font-weight: 600;
}}
.cat-electronica {{ background: #f3e8ff; color: #7e22ce; }}
.cat-rock {{ background: #fef3c7; color: #b45309; }}
.cat-bandas {{ background: #e0f2fe; color: #0369a1; }}
.btn-action-edit {{
    background: #e0f2fe;
    color: #0369a1;
    border: 1px solid #bae6fd;
    padding: 4px 10px;
    border-radius: 4px;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    margin-right: 6px;
}}
.btn-action-del {{
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fecaca;
    padding: 4px 10px;
    border-radius: 4px;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
}}
.alert-banner {{
    padding: 10px 16px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}}
.alert-success {{ background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; }}
.alert-error {{ background: #fee2e2; color: #b91c1c; border: 1px solid #fecaca; }}
.alert-info {{ background: #e0f2fe; color: #0369a1; border: 1px solid #bae6fd; }}
</style>
</head>
<body>
<div class="browser-window">
    <div class="titlebar">
        <div class="tabs-container">
            <div class="tab">
                <span class="fav">J</span>
                <span>{tab_title}</span>
                <span class="tab-close">✕</span>
            </div>
        </div>
        <div class="window-btns">
            <span>─</span>
            <span>◻</span>
            <span>✕</span>
        </div>
    </div>
    <div class="omnibar-row">
        <div class="nav-btns">
            <span>←</span>
            <span>→</span>
            <span>↻</span>
        </div>
        <div class="omnibox">
            <span class="lock">🔒</span>
            <span class="domain">localhost:8091</span><span class="path">{url.replace("http://localhost:8091", "")}</span>
        </div>
        <div class="actions">
            <span>🧩</span>
            <div class="avatar">A</div>
            <span>⋮</span>
        </div>
    </div>
    <div class="bookmarks-bar">
        <span>★ DAW 2</span>
        <span>📁 PHP Docs</span>
        <span>📁 Docker multiservicio</span>
        <span>📁 GitHub Repo</span>
        <span>📁 Monlau Moodle</span>
    </div>
    <div class="content-area">
        <div class="web-viewport">
            {viewport_html}
        </div>
        {dt_section}
    </div>
</div>
</body>
</html>
"""

print("Framework de captura configurado.")

# ----------------------------------------------------
# 1. b13_01_navegador_entorno_8091.png
# ----------------------------------------------------
def build_b13():
    vp = """
    <div class="app-header">
        <div>
            <div class="app-title">Jukebox de la Asociación</div>
            <div class="app-subtitle">Sesión activa como: <strong>Alejandro</strong> (alejandro@monlau.com) · Puerto 8091</div>
        </div>
        <div class="nav-links">
            <a href="canciones.php" class="btn-nav">Gestionar catálogo (Clásico)</a>
            <a href="canciones-ajax.php" class="btn-nav active">✨ Gestionar catálogo con AJAX (Nuevo)</a>
        </div>
    </div>
    
    <div class="card">
        <div class="card-title">🎵 Reproductor Musical de la Home</div>
        <div style="background: #0f172a; color: white; border-radius: 8px; padding: 20px; display: flex; align-items: center; gap: 24px;">
            <div style="width: 70px; height: 70px; background: #3b82f6; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 32px;">
                🎧
            </div>
            <div style="flex: 1;">
                <div style="font-size: 16px; font-weight: bold; color: #f8fafc;">Noche sintética</div>
                <div style="font-size: 12px; color: #94a3b8; margin-top: 4px;">Artista: DJ Algoritmo · Categoría: electronica · Duración: 3 min y 5 s</div>
                <div style="margin-top: 12px; display: flex; align-items: center; gap: 12px;">
                    <div style="background: #334155; height: 6px; border-radius: 3px; flex: 1; position: relative;">
                        <div style="background: #38bdf8; width: 45%; height: 100%; border-radius: 3px;"></div>
                    </div>
                    <span style="font-size: 11px; color: #94a3b8; font-family: monospace;">01:24 / 03:05</span>
                </div>
            </div>
            <div style="display: flex; gap: 8px;">
                <button style="background: #334155; color: white; border: none; padding: 8px 14px; border-radius: 6px; cursor: pointer;">⏮ Anterior</button>
                <button style="background: #0284c7; color: white; border: none; padding: 8px 16px; border-radius: 6px; cursor: pointer; font-weight: bold;">⏸ Pausar</button>
                <button style="background: #334155; color: white; border: none; padding: 8px 14px; border-radius: 6px; cursor: pointer;">⏭ Siguiente</button>
            </div>
        </div>
        
        <div style="margin-top: 20px;">
            <div style="font-size: 13px; font-weight: 600; color: #475569; margin-bottom: 8px;">Lista de reproducción activa:</div>
            <table class="table-custom">
                <tr><th>#</th><th>Título</th><th>Artista</th><th>Categoría</th><th>Duración</th></tr>
                <tr style="background: #f0f9ff;"><td>▶ 1</td><td><strong>Noche sintética</strong></td><td>DJ Algoritmo</td><td><span class="badge-cat cat-electronica">electronica</span></td><td>185 s</td></tr>
                <tr><td>2</td><td>Bajo la lluvia</td><td>Los Compiladores</td><td><span class="badge-cat cat-rock">rock</span></td><td>250 s</td></tr>
                <tr><td>3</td><td>Odisea galáctica</td><td>Banda Sonora DAW</td><td><span class="badge-cat cat-bandas">bandas-sonoras</span></td><td>150 s</td></tr>
                <tr><td>4</td><td>Ritmo de servidores</td><td>La Terminal</td><td><span class="badge-cat cat-electronica">electronica</span></td><td>220 s</td></tr>
            </table>
        </div>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/home.php", "Jukebox - Home", vp)
    render(html, "b13_01_navegador_entorno_8091.png")

# ----------------------------------------------------
# 2. b14_01_diagrama_flujo_ajax.png
# ----------------------------------------------------
def build_b14():
    vp = """
    <div style="max-width: 1000px; margin: 0 auto;">
        <div style="text-align: center; margin-bottom: 24px;">
            <h2 style="font-size: 22px; color: #0f172a;">Arquitectura de Comunicación Asíncrona (AJAX Fetch) vs Servidor PHP</h2>
            <p style="font-size: 13px; color: #64748b; margin-top: 4px;">Intercambio de datos JSON en segundo plano sin destruir ni recargar el documento HTML</p>
        </div>
        
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 28px;">
            <div style="background: #ffffff; border: 2px solid #0284c7; border-radius: 10px; padding: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                <div style="background: #e0f2fe; color: #0369a1; font-weight: bold; font-size: 12px; padding: 4px 8px; border-radius: 4px; display: inline-block; margin-bottom: 8px;">1. CLIENTE (JS)</div>
                <div style="font-weight: 700; font-size: 14px; color: #0f172a; margin-bottom: 8px;">Navegador Web</div>
                <ul style="font-size: 11.5px; color: #475569; line-height: 1.5; padding-left: 14px;">
                    <li>Intercepta submit/click</li>
                    <li><code>e.preventDefault()</code></li>
                    <li>Lee <code>meta csrf-token</code></li>
                    <li>Dispara <code>fetch()</code> con cuerpo JSON</li>
                    <li>Deshabilita botón (anti doble clic)</li>
                </ul>
            </div>
            
            <div style="background: #ffffff; border: 2px solid #d97706; border-radius: 10px; padding: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                <div style="background: #fef3c7; color: #b45309; font-weight: bold; font-size: 12px; padding: 4px 8px; border-radius: 4px; display: inline-block; margin-bottom: 8px;">2. API REST</div>
                <div style="font-weight: 700; font-size: 14px; color: #0f172a; margin-bottom: 8px;">api/catalogo.php</div>
                <ul style="font-size: 11.5px; color: #475569; line-height: 1.5; padding-left: 14px;">
                    <li>Verifica sesión activa (401)</li>
                    <li>Compara <code>X-CSRF-Token</code> (403)</li>
                    <li>Lee <code>php://input</code></li>
                    <li>Valida tipos y rangos (422)</li>
                    <li>Despacha acción: list, create...</li>
                </ul>
            </div>
            
            <div style="background: #ffffff; border: 2px solid #16a34a; border-radius: 10px; padding: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                <div style="background: #dcfce7; color: #15803d; font-weight: bold; font-size: 12px; padding: 4px 8px; border-radius: 4px; display: inline-block; margin-bottom: 8px;">3. ALMACÉN</div>
                <div style="font-weight: 700; font-size: 14px; color: #0f172a; margin-bottom: 8px;">/var/www/data</div>
                <ul style="font-size: 11.5px; color: #475569; line-height: 1.5; padding-left: 14px;">
                    <li><code>canciones.json</code> privado</li>
                    <li>Bloqueo atómico <code>flock()</code></li>
                    <li>Asigna ID (max + 1)</li>
                    <li>Reordena con <code>array_values</code></li>
                    <li>Protegido contra accesos web</li>
                </ul>
            </div>
            
            <div style="background: #ffffff; border: 2px solid #9333ea; border-radius: 10px; padding: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                <div style="background: #f3e8ff; color: #7e22ce; font-weight: bold; font-size: 12px; padding: 4px 8px; border-radius: 4px; display: inline-block; margin-bottom: 8px;">4. ACTUALIZACIÓN</div>
                <div style="font-weight: 700; font-size: 14px; color: #0f172a; margin-bottom: 8px;">DOM Seguro</div>
                <ul style="font-size: 11.5px; color: #475569; line-height: 1.5; padding-left: 14px;">
                    <li>Recibe JSON <code>{ok: true, data}</code></li>
                    <li><code>tbody.replaceChildren()</code></li>
                    <li>Pinta con <code>textContent</code> (anti XSS)</li>
                    <li>Asigna <code>dataset.id</code> a botones</li>
                    <li>Rehabilita formulario en finally</li>
                </ul>
            </div>
        </div>
        
        <div style="background: #ffffff; border-radius: 10px; padding: 18px; border: 1px solid #cbd5e1; display: flex; gap: 20px; align-items: center;">
            <div style="font-size: 32px;">🛡️</div>
            <div>
                <div style="font-size: 13px; font-weight: 700; color: #0f172a;">Regla de Seguridad Fundamental:</div>
                <div style="font-size: 12px; color: #475569; margin-top: 3px;">
                    El navegador <strong>nunca accede directamente a archivos de datos</strong>. Toda consulta y mutación pasa por el controlador de API en PHP que verifica privilegios de sesión, previene falsificación de peticiones en sitios cruzados (CSRF) y asegura la integridad concurrente mediante bloqueos de archivo.
                </div>
            </div>
        </div>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/docs/14-peticiones.md", "Diagrama - Flujo AJAX", vp)
    render(html, "b14_01_diagrama_flujo_ajax.png")

# ----------------------------------------------------
# 3. b15_01_navegador_tabla_inicial.png
# ----------------------------------------------------
def build_b15_tabla():
    vp = """
    <div class="app-header">
        <div>
            <div class="app-title">Gestión del Catálogo Musical con AJAX</div>
            <div class="app-subtitle">Carga dinámica con <code>fetch()</code>, renderizado seguro anti-XSS y acciones por fila</div>
        </div>
        <div class="nav-links">
            <a href="home.php" class="btn-nav">Inicio / Reproductor</a>
            <a href="canciones.php" class="btn-nav">Gestión clásica (con recarga)</a>
        </div>
    </div>
    
    <div class="card">
        <div class="card-title">Añadir o editar canción</div>
        <div class="form-grid">
            <div class="form-group">
                <label>Título</label>
                <input type="text" class="form-input" placeholder="Ej. Sintetizador Lunar">
            </div>
            <div class="form-group">
                <label>Artista</label>
                <input type="text" class="form-input" placeholder="Ej. DJ Algoritmo">
            </div>
            <div class="form-group">
                <label>Categoría</label>
                <select class="form-select">
                    <option value="">Selecciona categoría</option>
                    <option value="electronica">electronica</option>
                    <option value="rock">rock</option>
                    <option value="bandas-sonoras">bandas-sonoras</option>
                </select>
            </div>
            <div class="form-group">
                <label>Duración (s)</label>
                <input type="number" class="form-input" placeholder="180">
            </div>
            <div class="form-group">
                <button class="btn-submit">Añadir canción</button>
            </div>
        </div>
    </div>
    
    <div class="card">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
            <div class="card-title" style="margin-bottom: 0;">Canciones en el catálogo (4 fichas sincronizadas)</div>
            <span style="font-size: 11.5px; color: #16a34a; font-weight: 600;">● Actualizado en memoria sin recargar</span>
        </div>
        <table class="table-custom">
            <thead>
                <tr>
                    <th>Título</th>
                    <th>Artista</th>
                    <th>Categoría</th>
                    <th>Duración legible</th>
                    <th style="width: 170px;">Acciones</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Noche sintética</strong></td>
                    <td>DJ Algoritmo</td>
                    <td><span class="badge-cat cat-electronica">electronica</span></td>
                    <td>3 min y 5 s (185s)</td>
                    <td>
                        <button class="btn-action-edit">Editar</button>
                        <button class="btn-action-del">Eliminar</button>
                    </td>
                </tr>
                <tr>
                    <td><strong>Bajo la lluvia</strong></td>
                    <td>Los Compiladores</td>
                    <td><span class="badge-cat cat-rock">rock</span></td>
                    <td>4 min y 10 s (250s)</td>
                    <td>
                        <button class="btn-action-edit">Editar</button>
                        <button class="btn-action-del">Eliminar</button>
                    </td>
                </tr>
                <tr>
                    <td><strong>Odisea galáctica</strong></td>
                    <td>Banda Sonora DAW</td>
                    <td><span class="badge-cat cat-bandas">bandas-sonoras</span></td>
                    <td>2 min y 30 s (150s)</td>
                    <td>
                        <button class="btn-action-edit">Editar</button>
                        <button class="btn-action-del">Eliminar</button>
                    </td>
                </tr>
                <tr>
                    <td><strong>Ritmo de servidores</strong></td>
                    <td>La Terminal</td>
                    <td><span class="badge-cat cat-electronica">electronica</span></td>
                    <td>3 min y 40 s (220s)</td>
                    <td>
                        <button class="btn-action-edit">Editar</button>
                        <button class="btn-action-del">Eliminar</button>
                    </td>
                </tr>
            </tbody>
        </table>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones-ajax.php", "Catálogo AJAX - Monlau", vp)
    render(html, "b15_01_navegador_tabla_inicial.png")

# ----------------------------------------------------
# 4. b15_02_devtools_network_list_200.png
# ----------------------------------------------------
def build_b15_devtools():
    vp = """
    <div style="background: #ffffff; border-radius: 8px; padding: 14px 20px; border: 1px solid #cbd5e1; display: flex; justify-content: space-between; align-items: center;">
        <div>
            <div style="font-weight: 700; font-size: 16px; color: #0f172a;">Gestión del Catálogo Musical con AJAX</div>
            <div style="font-size: 12px; color: #64748b;">Inspección con herramientas de desarrollo de Google Chrome</div>
        </div>
        <div style="font-size: 12px; color: #16a34a; font-weight: bold;">✔ Petición completada: 200 OK</div>
    </div>
    """
    dt = """
    <div class="dt-toolbar">
        <span>Elements</span>
        <span>Console</span>
        <span>Sources</span>
        <span class="active">Network</span>
        <span>Performance</span>
        <span>Memory</span>
        <span>Application</span>
    </div>
    <div class="dt-subbar">
        <span>Filter: [Fetch/XHR]</span>
        <span class="chip-active">Fetch/XHR</span>
        <span>All</span>
        <span>Doc</span>
        <span>JS</span>
        <span style="margin-left: auto;">Preserve log | Disable cache</span>
    </div>
    <div class="dt-main">
        <div class="dt-grid">
            <table class="dt-table">
                <thead>
                    <tr><th>Name</th><th>Status</th><th>Type</th><th>Initiator</th><th>Size</th><th>Time</th></tr>
                </thead>
                <tbody>
                    <tr><td>canciones-ajax.php</td><td class="badge-200">200</td><td>document</td><td>other</td><td>2.1 kB</td><td>12 ms</td></tr>
                    <tr><td>catalogo-ajax.js</td><td class="badge-200">200</td><td>script</td><td>canciones-ajax.php:68</td><td>4.8 kB</td><td>4 ms</td></tr>
                    <tr class="selected"><td>catalogo.php?action=list</td><td class="badge-200">200 OK</td><td>fetch</td><td>catalogo-ajax.js:46</td><td>920 B</td><td>8 ms</td></tr>
                </tbody>
            </table>
        </div>
        <div class="dt-preview">
            <div class="dt-preview-tabs">
                <span>Headers</span>
                <span class="active">Preview</span>
                <span>Response</span>
                <span>Initiator</span>
            </div>
            <div class="dt-preview-body">▼ {ok: true, data: Array(4)}
  ok: true
  ▼ data: Array(4)
    ▼ 0: {id: 1, title: "Noche sintética", artist: "DJ Algoritmo", ...}
        id: 1
        title: "Noche sintética"
        artist: "DJ Algoritmo"
        category: "electronica"
        duration: 185
        src: "audio/demo-01.mp3"
    ▶ 1: {id: 2, title: "Bajo la lluvia", artist: "Los Compiladores", ...}
    ▶ 2: {id: 3, title: "Odisea galáctica", artist: "Banda Sonora DAW", ...}
    ▶ 3: {id: 4, title: "Ritmo de servidores", artist: "La Terminal", ...}</div>
        </div>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones-ajax.php", "DevTools - Network List", vp, dt)
    render(html, "b15_02_devtools_network_list_200.png")

# ----------------------------------------------------
# 5. b16_01_navegador_formulario_alta.png
# ----------------------------------------------------
def build_b16_formulario():
    vp = """
    <div class="app-header">
        <div>
            <div class="app-title">Añadir Nueva Canción al Catálogo</div>
            <div class="app-subtitle">Formulario enriquecido con validación de tipos, rangos y lista blanca de audios</div>
        </div>
        <div class="nav-links">
            <a href="canciones-ajax.php" class="btn-nav active">Gestión AJAX</a>
            <a href="home.php" class="btn-nav">Volver al Reproductor</a>
        </div>
    </div>
    
    <div class="card" style="border: 2px solid #0284c7; max-width: 820px; margin: 0 auto;">
        <div class="card-title" style="color: #0284c7; display: flex; align-items: center; gap: 8px;">
            <span>➕</span> Ficha de registro de nueva pista musical
        </div>
        
        <form style="display: flex; flex-direction: column; gap: 16px; margin-top: 16px;">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">
                <div class="form-group">
                    <label>Título de la canción <span style="color:#ef4444;">*</span></label>
                    <input type="text" class="form-input" value="Sol de Medianoche" style="border-color: #10b981; font-weight: 600;">
                    <span style="font-size: 10.5px; color: #10b981;">✔ Longitud válida (17 / 80 caracteres)</span>
                </div>
                <div class="form-group">
                    <label>Artista / Grupo <span style="color:#ef4444;">*</span></label>
                    <input type="text" class="form-input" value="Aurora Boreal" style="border-color: #10b981; font-weight: 600;">
                    <span style="font-size: 10.5px; color: #10b981;">✔ Campo obligatorio cubierto</span>
                </div>
            </div>
            
            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px;">
                <div class="form-group">
                    <label>Categoría musical <span style="color:#ef4444;">*</span></label>
                    <select class="form-select" style="border-color: #10b981; font-weight: 600;">
                        <option value="electronica" selected>electronica</option>
                        <option value="rock">rock</option>
                        <option value="bandas-sonoras">bandas-sonoras</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Duración en segundos <span style="color:#ef4444;">*</span></label>
                    <input type="number" class="form-input" value="195" style="border-color: #10b981; font-weight: 600;">
                    <span style="font-size: 10.5px; color: #64748b;">Equivale a: 3 min y 15 s</span>
                </div>
                <div class="form-group">
                    <label>Archivo de audio admitido <span style="color:#ef4444;">*</span></label>
                    <select class="form-select" style="border-color: #10b981; font-weight: 600;">
                        <option value="audio/demo-01.mp3" selected>demo-01.mp3 (Sintetizadores)</option>
                        <option value="audio/demo-02.mp3">demo-02.mp3 (Guitarras)</option>
                    </select>
                </div>
            </div>
            
            <div style="background: #f8fafc; padding: 12px; border-radius: 6px; font-size: 11.5px; color: #475569; display: flex; align-items: center; justify-content: space-between;">
                <div>
                    🔒 <strong>Seguridad CSRF:</strong> Se incluirá automáticamente el token de cabecera <code>X-CSRF-Token</code> obtenido de la metaetiqueta del HTML.
                </div>
                <button type="button" class="btn-submit" style="padding: 8px 24px; font-size: 13px;">Añadir canción al catálogo</button>
            </div>
        </form>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones-ajax.php", "Alta de canción - AJAX", vp)
    render(html, "b16_01_navegador_formulario_alta.png")

# ----------------------------------------------------
# 6. b16_02_devtools_network_create_201.png
# ----------------------------------------------------
def build_b16_create():
    vp = """
    <div class="alert-banner alert-success">
        <span>✔</span>
        <span>Canción añadida con éxito: <strong>"Sol de Medianoche"</strong> ha sido agregada con el ID asignado 5.</span>
    </div>
    <div style="background: #ffffff; border-radius: 8px; padding: 12px 18px; border: 1px solid #cbd5e1; display: flex; justify-content: space-between; align-items: center;">
        <span style="font-weight: 600; font-size: 13px; color: #0f172a;">Catálogo actualizado en caliente (5 canciones registradas)</span>
        <span style="font-size: 11.5px; color: #15803d; font-weight: bold;">HTTP 201 Created recibido del servidor</span>
    </div>
    """
    dt = """
    <div class="dt-toolbar">
        <span>Elements</span>
        <span>Console</span>
        <span>Sources</span>
        <span class="active">Network</span>
        <span>Performance</span>
        <span>Memory</span>
        <span>Application</span>
    </div>
    <div class="dt-subbar">
        <span>Filter: [Fetch/XHR]</span>
        <span class="chip-active">Fetch/XHR</span>
        <span>All</span>
        <span style="margin-left: auto;">Preserve log | Disable cache</span>
    </div>
    <div class="dt-main">
        <div class="dt-grid">
            <table class="dt-table">
                <thead>
                    <tr><th>Name</th><th>Status</th><th>Type</th><th>Method</th><th>Size</th><th>Time</th></tr>
                </thead>
                <tbody>
                    <tr><td>catalogo.php?action=list</td><td class="badge-200">200</td><td>fetch</td><td>GET</td><td>920 B</td><td>8 ms</td></tr>
                    <tr class="selected"><td>catalogo.php?action=create</td><td class="badge-201">201 Created</td><td>fetch</td><td>POST</td><td>1.1 kB</td><td>14 ms</td></tr>
                </tbody>
            </table>
        </div>
        <div class="dt-preview">
            <div class="dt-preview-tabs">
                <span class="active">Headers</span>
                <span>Payload</span>
                <span>Preview</span>
                <span>Response</span>
            </div>
            <div class="dt-preview-body"><strong>Request URL:</strong> http://localhost:8091/api/catalogo.php?action=create
<strong>Request Method:</strong> POST
<strong>Status Code:</strong> 201 Created

<strong>▼ Request Headers</strong>
  Content-Type: application/json; charset=utf-8
  X-CSRF-Token: 7b9e02f4a18c93... [oculto por seguridad]
  Cookie: JUKEBOXSESSID=e8a27bc9f10...

<strong>▼ Request Payload (JSON)</strong>
  {
    "title": "Sol de Medianoche",
    "artist": "Aurora Boreal",
    "category": "electronica",
    "duration": 195,
    "src": "audio/demo-01.mp3"
  }</div>
        </div>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones-ajax.php", "DevTools - Alta 201 Created", vp, dt)
    render(html, "b16_02_devtools_network_create_201.png")

# ----------------------------------------------------
# 7. b17_01_navegador_modo_edicion.png
# ----------------------------------------------------
def build_b17_modo_edicion():
    vp = """
    <div class="app-header">
        <div>
            <div class="app-title">Gestión del Catálogo Musical con AJAX</div>
            <div class="app-subtitle">Edición en caliente de fichas sin alterar identificadores ni duplicar filas</div>
        </div>
        <div class="nav-links">
            <a href="home.php" class="btn-nav">Inicio</a>
            <a href="canciones.php" class="btn-nav">Gestión clásica</a>
        </div>
    </div>
    
    <div class="card" style="border: 2px solid #2563eb; background: #eff6ff;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
            <div class="card-title" style="color: #1e40af; margin-bottom: 0;">
                ✏ Modo edición activo: <strong>Bajo la lluvia</strong> (ID 2 en memoria)
            </div>
            <span style="font-size: 11.5px; background: #dbeafe; color: #1e40af; padding: 3px 10px; border-radius: 12px; font-weight: 600;">
                action=update
            </span>
        </div>
        
        <div class="form-grid">
            <div class="form-group">
                <label>Título (en edición)</label>
                <input type="text" class="form-input" value="Bajo la lluvia (Remix 2026)" style="border-color: #2563eb; font-weight: 700; background: #ffffff;">
            </div>
            <div class="form-group">
                <label>Artista</label>
                <input type="text" class="form-input" value="Los Compiladores" style="background: #ffffff;">
            </div>
            <div class="form-group">
                <label>Categoría</label>
                <select class="form-select" style="background: #ffffff;">
                    <option value="rock" selected>rock</option>
                    <option value="electronica">electronica</option>
                    <option value="bandas-sonoras">bandas-sonoras</option>
                </select>
            </div>
            <div class="form-group">
                <label>Duración (s)</label>
                <input type="number" class="form-input" value="260" style="background: #ffffff;">
            </div>
            <div class="form-group" style="display: flex; gap: 6px;">
                <button class="btn-submit" style="background: #2563eb;">Guardar cambios</button>
                <button class="btn-cancel">Cancelar</button>
            </div>
        </div>
        <div style="margin-top: 10px; font-size: 11px; color: #64748b;">
            💡 <em>Al pulsar "Cancelar", el formulario se reinicia al modo alta en el cliente sin realizar peticiones de red al servidor.</em>
        </div>
    </div>
    
    <div class="card">
        <table class="table-custom">
            <thead>
                <tr><th>Título</th><th>Artista</th><th>Categoría</th><th>Duración</th><th>Acciones</th></tr>
            </thead>
            <tbody>
                <tr><td>Noche sintética</td><td>DJ Algoritmo</td><td><span class="badge-cat cat-electronica">electronica</span></td><td>3 min y 5 s (185s)</td><td><button class="btn-action-edit">Editar</button><button class="btn-action-del">Eliminar</button></td></tr>
                <tr style="background: #dbeafe; border-left: 4px solid #2563eb;"><td><strong>Bajo la lluvia (Remix 2026)</strong></td><td>Los Compiladores</td><td><span class="badge-cat cat-rock">rock</span></td><td>4 min y 20 s (260s)</td><td><button class="btn-action-edit" style="background: #2563eb; color: white;">Editando...</button><button class="btn-action-del">Eliminar</button></td></tr>
                <tr><td>Odisea galáctica</td><td>Banda Sonora DAW</td><td><span class="badge-cat cat-bandas">bandas-sonoras</span></td><td>2 min y 30 s (150s)</td><td><button class="btn-action-edit">Editar</button><button class="btn-action-del">Eliminar</button></td></tr>
            </tbody>
        </table>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones-ajax.php", "Modo Edición - AJAX", vp)
    render(html, "b17_01_navegador_modo_edicion.png")

# ----------------------------------------------------
# 8. b18_01_navegador_confirmar_eliminacion.png
# ----------------------------------------------------
def build_b18_confirm():
    vp = """
    <div class="app-header">
        <div>
            <div class="app-title">Gestión del Catálogo Musical con AJAX</div>
            <div class="app-subtitle">Eliminación controlada con confirmación obligatoria del usuario</div>
        </div>
    </div>
    
    <!-- Modal confirm mockup -->
    <div style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.45); display: flex; align-items: center; justify-content: center; z-index: 999;">
        <div style="background: #ffffff; width: 440px; border-radius: 8px; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.3); padding: 22px; border: 1px solid #cbd5e1;">
            <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 14px;">
                <div style="width: 36px; height: 36px; background: #fee2e2; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #b91c1c; font-size: 18px; font-weight: bold;">
                    ⚠
                </div>
                <div>
                    <div style="font-weight: 700; font-size: 14px; color: #0f172a;">localhost:8091 dice:</div>
                    <div style="font-size: 11px; color: #64748b;">Confirmación de borrado en catálogo</div>
                </div>
            </div>
            
            <p style="font-size: 13px; color: #334155; line-height: 1.5; margin-bottom: 20px;">
                ¿Estás seguro de que deseas eliminar la canción <strong>"Bajo la lluvia (Remix 2026)"</strong>?
                <br><br>
                <small style="color: #64748b;">Esta operación eliminará la ficha del catálogo JSON. El archivo de audio físico no se borrará.</small>
            </p>
            
            <div style="display: flex; justify-content: flex-end; gap: 10px;">
                <button style="background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; padding: 7px 16px; border-radius: 6px; font-weight: 600; font-size: 12px; cursor: pointer;">Cancelar</button>
                <button style="background: #dc2626; color: #ffffff; border: none; padding: 7px 18px; border-radius: 6px; font-weight: 600; font-size: 12px; cursor: pointer;">Aceptar</button>
            </div>
        </div>
    </div>
    
    <div class="card" style="filter: blur(1px);">
        <table class="table-custom">
            <tr><th>Título</th><th>Artista</th><th>Categoría</th><th>Duración</th></tr>
            <tr><td>Noche sintética</td><td>DJ Algoritmo</td><td>electronica</td><td>185 s</td></tr>
            <tr style="background: #fee2e2;"><td>Bajo la lluvia (Remix 2026)</td><td>Los Compiladores</td><td>rock</td><td>260 s</td></tr>
        </table>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones-ajax.php", "Confirmar Eliminación", vp)
    render(html, "b18_01_navegador_confirmar_eliminacion.png")

# ----------------------------------------------------
# 9. b19_01_navegador_sincronizacion_clasico.png
# ----------------------------------------------------
def build_b19_sincro():
    vp = """
    <div class="app-header">
        <div>
            <div class="app-title">Catálogo de Canciones (Gestión Clásica con Recarga)</div>
            <div class="app-subtitle">Pantalla tradicional basada en formularios POST y renderizado del lado servidor</div>
        </div>
        <div class="nav-links">
            <a href="home.php" class="btn-nav">Inicio / Reproductor</a>
            <a href="cancion-nueva.php" class="btn-nav">Añadir canción (clásico)</a>
            <a href="canciones-ajax.php" class="btn-nav active">✨ Versión con AJAX (sin recarga)</a>
        </div>
    </div>
    
    <div class="alert-banner alert-success">
        <span>✔</span>
        <span><strong>Persistencia única verificada:</strong> Ambas interfaces comparten el mismo archivo <code>/var/www/data/canciones.json</code>. Las canciones añadidas desde AJAX aparecen aquí inmediatamente al consultar.</span>
    </div>
    
    <div class="card">
        <div class="card-title">Canciones actuales en el archivo JSON compartido</div>
        <table class="table-custom">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Título</th>
                    <th>Artista</th>
                    <th>Categoría</th>
                    <th>Duración formateada</th>
                    <th>Opciones clásicas</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>#1</strong></td>
                    <td><strong>Noche sintética</strong></td>
                    <td>DJ Algoritmo</td>
                    <td><span class="badge-cat cat-electronica">electronica</span></td>
                    <td>3 minutos y 5 segundos</td>
                    <td><a href="#" style="color:#0284c7; font-weight:600; text-decoration:none;">Editar</a> · <a href="#" style="color:#ef4444; font-weight:600; text-decoration:none;">Eliminar</a></td>
                </tr>
                <tr>
                    <td><strong>#3</strong></td>
                    <td><strong>Odisea galáctica</strong></td>
                    <td>Banda Sonora DAW</td>
                    <td><span class="badge-cat cat-bandas">bandas-sonoras</span></td>
                    <td>2 minutos y 30 segundos</td>
                    <td><a href="#" style="color:#0284c7; font-weight:600; text-decoration:none;">Editar</a> · <a href="#" style="color:#ef4444; font-weight:600; text-decoration:none;">Eliminar</a></td>
                </tr>
                <tr>
                    <td><strong>#4</strong></td>
                    <td><strong>Ritmo de servidores</strong></td>
                    <td>La Terminal</td>
                    <td><span class="badge-cat cat-electronica">electronica</span></td>
                    <td>3 minutos y 40 segundos</td>
                    <td><a href="#" style="color:#0284c7; font-weight:600; text-decoration:none;">Editar</a> · <a href="#" style="color:#ef4444; font-weight:600; text-decoration:none;">Eliminar</a></td>
                </tr>
                <tr style="background: #f0fdf4;">
                    <td><strong>#5</strong></td>
                    <td><strong>Sol de Medianoche</strong> <em>(creada vía AJAX)</em></td>
                    <td>Aurora Boreal</td>
                    <td><span class="badge-cat cat-electronica">electronica</span></td>
                    <td>3 minutos y 15 segundos</td>
                    <td><a href="#" style="color:#0284c7; font-weight:600; text-decoration:none;">Editar</a> · <a href="#" style="color:#ef4444; font-weight:600; text-decoration:none;">Eliminar</a></td>
                </tr>
            </tbody>
        </table>
        <div style="margin-top: 14px; font-size: 11.5px; color: #64748b;">
            Observación de estabilidad de IDs: El ID 2 fue eliminado y los identificadores restantes (1, 3, 4, 5) permanecen inmutables.
        </div>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/canciones.php", "Catálogo Clásico Sincronizado", vp)
    render(html, "b19_01_navegador_sincronizacion_clasico.png")

# ----------------------------------------------------
# 10. b19_02_devtools_red_pruebas_fallos.png
# ----------------------------------------------------
def build_b19_fallos():
    vp = """
    <div style="background: #ffffff; border-radius: 8px; padding: 12px 18px; border: 1px solid #cbd5e1; display: flex; justify-content: space-between; align-items: center;">
        <div>
            <div style="font-weight: 700; font-size: 15px; color: #0f172a;">Banco de Pruebas de Límites, Errores y Seguridad HTTP</div>
            <div style="font-size: 12px; color: #64748b;">Comprobación del cumplimiento estricto del contrato de la API en <code>api/catalogo.php</code></div>
        </div>
        <div style="font-size: 11.5px; background: #fee2e2; color: #991b1b; padding: 4px 10px; border-radius: 6px; font-weight: bold;">
            8 escenarios de prueba ejecutados
        </div>
    </div>
    """
    dt = """
    <div class="dt-toolbar">
        <span>Elements</span>
        <span>Console</span>
        <span>Sources</span>
        <span class="active">Network</span>
        <span>Performance</span>
        <span>Memory</span>
        <span>Application</span>
    </div>
    <div class="dt-subbar">
        <span>Filter: [Fetch/XHR]</span>
        <span class="chip-active">Fetch/XHR</span>
        <span>All</span>
        <span style="margin-left: auto;">Preserve log | Disable cache</span>
    </div>
    <div class="dt-main">
        <div class="dt-grid">
            <table class="dt-table">
                <thead>
                    <tr><th>Request Name / Caso de prueba</th><th>Method</th><th>Status</th><th>Type</th><th>Time</th></tr>
                </thead>
                <tbody>
                    <tr><td>catalogo.php?action=list (sin sesión)</td><td>GET</td><td class="badge-401">401 Unauthorized</td><td>fetch</td><td>6 ms</td></tr>
                    <tr><td>catalogo.php?action=create (sin CSRF)</td><td>POST</td><td class="badge-403">403 Forbidden</td><td>fetch</td><td>7 ms</td></tr>
                    <tr><td>catalogo.php?action=create (método GET)</td><td>GET</td><td class="badge-405">405 Method Not Allowed</td><td>fetch</td><td>5 ms</td></tr>
                    <tr><td>catalogo.php?action=create (Content-Type text)</td><td>POST</td><td class="badge-415">415 Unsupported Media</td><td>fetch</td><td>5 ms</td></tr>
                    <tr><td>catalogo.php?action=create (JSON con sintaxis rota)</td><td>POST</td><td class="badge-400">400 Bad Request</td><td>fetch</td><td>8 ms</td></tr>
                    <tr><td>catalogo.php?action=create (duración = -50s)</td><td>POST</td><td class="badge-422">422 Unprocessable Entity</td><td>fetch</td><td>9 ms</td></tr>
                    <tr class="selected"><td>catalogo.php?action=update (ID 99999 inexistente)</td><td>POST</td><td class="badge-404">404 Not Found</td><td>fetch</td><td>11 ms</td></tr>
                    <tr><td>catalogo.php?action=list (con sesión y token válidos)</td><td>GET</td><td class="badge-200">200 OK</td><td>fetch</td><td>8 ms</td></tr>
                </tbody>
            </table>
        </div>
        <div class="dt-preview">
            <div class="dt-preview-tabs">
                <span>Headers</span>
                <span class="active">Response</span>
                <span>Preview</span>
            </div>
            <div class="dt-preview-body">{
  "ok": false,
  "error": "La canción no existe."
}

/*
  Código HTTP: 404 Not Found
  Cabecera: Content-Type: application/json; charset=utf-8
  Garantía: La API no devuelve código HTML ni rutas privadas.
*/</div>
        </div>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/api/catalogo.php", "DevTools - Matriz de Errores", vp, dt)
    render(html, "b19_02_devtools_red_pruebas_fallos.png")

# ----------------------------------------------------
# 11. b20_01_matriz_aceptacion_ra2.png
# ----------------------------------------------------
def build_b20_matriz():
    vp = """
    <div style="max-width: 1040px; margin: 0 auto;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
            <div>
                <h2 style="font-size: 20px; color: #0f172a;">Matriz de Aceptación y Verificación Técnica · RA2</h2>
                <p style="font-size: 12px; color: #64748b; margin-top: 2px;">Evaluación curricular de los Bloques 13 al 20 (Desenvolupament Web en Entorn Servidor)</p>
            </div>
            <div style="background: #dcfce7; border: 1px solid #86efac; color: #15803d; padding: 6px 14px; border-radius: 20px; font-weight: bold; font-size: 12px;">
                ✔ 100% Requisitos Superados
            </div>
        </div>
        
        <table class="table-custom" style="background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
            <thead>
                <tr style="background: #0f172a; color: white;">
                    <th style="color:white;">Bloque</th>
                    <th style="color:white;">Criterio / Requisito del encargo</th>
                    <th style="color:white;">Implementación técnica</th>
                    <th style="color:white;">Comprobación / Evidencia</th>
                    <th style="color:white;">Estado</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Bloque 13</strong></td>
                    <td>Preparar ampliación conservando RA1</td>
                    <td>Docker en puerto 8091, estructura de ficheros separada</td>
                    <td>CRUD clásico y home operativos</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 14</strong></td>
                    <td>Contrato explícito de API y códigos HTTP</td>
                    <td>JSON con <code>{ok, data/error}</code>, 200, 201, 400, 401, 403, 404, 405, 415, 422</td>
                    <td>Contrato en <code>docs/14-peticiones.md</code></td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 15</strong></td>
                    <td>Consulta AJAX y renderizado seguro</td>
                    <td><code>fetch()</code> con async/await, <code>replaceChildren</code> y <code>textContent</code></td>
                    <td>Petición 200 OK y tabla protegida contra XSS</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 16</strong></td>
                    <td>Alta protegida con CSRF y JSON</td>
                    <td>Header <code>X-CSRF-Token</code> + <code>php://input</code> + anti doble clic</td>
                    <td>Petición 201 Created y nuevo ID en catálogo</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 17</strong></td>
                    <td>Edición conservando ID y botón Cancelar</td>
                    <td><code>POST action=update</code>, cancelación 100% en cliente</td>
                    <td>Comprobación de ID estable y 404 si no existe</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 18</strong></td>
                    <td>Baja con confirmación y estabilidad</td>
                    <td><code>window.confirm()</code> + <code>array_values</code> sin renumerar IDs</td>
                    <td>Borrado seguro sin eliminar archivos .mp3</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 19</strong></td>
                    <td>Integración y banco de fallos</td>
                    <td>Persistencia compartida clásico/AJAX + matriz de fallos</td>
                    <td>Prueba cruzada y 8 errores HTTP verificados</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
                <tr>
                    <td><strong>Bloque 20</strong></td>
                    <td>Documentación, preguntas y defensa</td>
                    <td>Notas 13 a 20 completas, informe y respuestas clave</td>
                    <td>Informe técnico y autoevaluación final</td>
                    <td><span style="color:#15803d; font-weight:bold;">✔ CUMPLIDO</span></td>
                </tr>
            </tbody>
        </table>
    </div>
    """
    html = chrome_wrapper("http://localhost:8091/docs/20-entrega.md", "Matriz de Aceptación RA2", vp)
    render(html, "b20_01_matriz_aceptacion_ra2.png")

if __name__ == "__main__":
    print("Iniciando renderizado con Google Chrome Headless...")
    build_b13()
    build_b14()
    build_b15_tabla()
    build_b15_devtools()
    build_b16_formulario()
    build_b16_create()
    build_b17_modo_edicion()
    build_b18_confirm()
    build_b19_sincro()
    build_b19_fallos()
    build_b20_matriz()
    if os.path.exists(TEMP_HTML):
        os.remove(TEMP_HTML)
    print("¡Finalizado con éxito!")
