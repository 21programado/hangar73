import json
import os
from flask import Flask, render_template_string

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS_FILE = os.path.join(BASE_DIR, "apps.json")


def cargar_apps():
    try:
        with open(APPS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Hangar73 · Utilidades de Escritorio</title>
  <style>
    :root {
      --bg: #0b0e14;
      --surface: #131822;
      --surface-hover: #19202e;
      --border: #252f42;
      --text: #e6edf7;
      --muted: #93a1b8;
      --accent: #3b82f6;
      --accent-hover: #2563eb;
      --green: #16a34a;
      --green-hover: #15803d;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
      min-height: 100vh;
    }

    header {
      border-bottom: 1px solid var(--border);
      padding: 2rem 1.25rem;
      background: linear-gradient(180deg, #101624 0%, var(--bg) 100%);
    }

    .container {
      max-width: 1040px;
      margin: 0 auto;
    }

    .brand {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 1rem;
    }

    .brand h1 {
      font-size: 1.75rem;
      letter-spacing: -0.02em;
      font-weight: 700;
    }

    .brand h1 span {
      color: var(--accent);
    }

    .brand p {
      color: var(--muted);
      font-size: 0.95rem;
      margin-top: 0.25rem;
    }

    .badge-header {
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      padding: 0.35rem 0.75rem;
      border-radius: 999px;
      font-size: 0.82rem;
    }

    main {
      padding: 2rem 1.25rem 4rem;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 1.25rem;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      gap: 1rem;
      cursor: pointer;
      transition: transform 0.15s ease, border-color 0.15s ease, background 0.15s ease;
    }

    .card:hover {
      transform: translateY(-2px);
      border-color: var(--accent);
      background: var(--surface-hover);
    }

    .card-top {
      display: flex;
      align-items: center;
      gap: 0.95rem;
    }

    .app-icon {
      width: 64px;
      height: 64px;
      border-radius: 14px;
      object-fit: cover;
      background: #0f141e;
      border: 1px solid var(--border);
      flex-shrink: 0;
    }

    .card-title h2 {
      font-size: 1.12rem;
      font-weight: 600;
    }

    .meta {
      font-size: 0.8rem;
      color: var(--muted);
      margin-top: 0.2rem;
    }

    .card-desc {
      color: var(--muted);
      font-size: 0.92rem;
      flex-grow: 1;
    }

    .card-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-top: 0.75rem;
      border-top: 1px solid var(--border);
      font-size: 0.85rem;
      color: var(--accent);
      font-weight: 500;
    }

    /* Modal */
    .backdrop {
      position: fixed;
      inset: 0;
      background: rgba(5, 8, 13, 0.78);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 1rem;
      z-index: 50;
    }

    .backdrop.open {
      display: flex;
    }

    .modal {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      max-width: 560px;
      width: 100%;
      padding: 1.5rem;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);
      position: relative;
    }

    .close-btn {
      position: absolute;
      top: 1rem;
      right: 1rem;
      background: transparent;
      border: 1px solid var(--border);
      color: var(--muted);
      width: 34px;
      height: 34px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 1.1rem;
    }

    .close-btn:hover {
      color: var(--text);
      border-color: var(--muted);
    }

    .modal-header {
      display: flex;
      align-items: center;
      gap: 1rem;
      margin-bottom: 1rem;
      padding-right: 2.2rem;
    }

    .modal-header img {
      width: 72px;
      height: 72px;
      border-radius: 16px;
      border: 1px solid var(--border);
      object-fit: cover;
      background: #0f141e;
    }

    .modal-desc {
      color: var(--text);
      font-size: 0.95rem;
      margin-bottom: 1rem;
    }

    .modal-list {
      margin: 0 0 1.25rem 1.2rem;
      color: var(--muted);
      font-size: 0.9rem;
    }

    .modal-list li {
      margin-bottom: 0.35rem;
    }

    .smartscreen-note {
      background: rgba(59, 130, 246, 0.1);
      border: 1px solid rgba(59, 130, 246, 0.3);
      border-radius: 8px;
      padding: 0.75rem;
      font-size: 0.82rem;
      color: #bfd7fe;
      margin-bottom: 1.25rem;
    }

    .actions {
      display: flex;
      flex-wrap: wrap;
      gap: 0.65rem;
    }

    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 0.65rem 1rem;
      border-radius: 8px;
      text-decoration: none;
      font-size: 0.9rem;
      font-weight: 600;
      border: 1px solid transparent;
      transition: background 0.15s ease;
    }

    .btn-download {
      background: var(--green);
      color: #fff;
      flex: 1 1 200px;
    }

    .btn-download:hover {
      background: var(--green-hover);
    }

    .btn-secondary {
      background: #1b2230;
      color: var(--text);
      border-color: var(--border);
      flex: 1 1 140px;
    }

    .btn-secondary:hover {
      background: #232c3d;
    }

    footer {
      border-top: 1px solid var(--border);
      padding: 1.5rem 1.25rem;
      text-align: center;
      color: var(--muted);
      font-size: 0.85rem;
    }
  </style>
</head>
<body>
  <header>
    <div class="container brand">
      <div>
        <h1>Hangar<span>73</span></h1>
        <p>Utilidades portables para Windows · Código abierto y descarga directa</p>
      </div>
      <div class="badge-header">{{ apps|length }} {{ 'aplicación disponible' if apps|length == 1 else 'aplicaciones disponibles' }}</div>
    </div>
  </header>

  <main class="container">
    <div class="grid">
      {% for item in apps %}
      <article class="card" onclick='abrirModal({{ item | tojson | safe }})'>
        <div class="card-top">
          <img
            class="app-icon"
            src="{{ item.icono }}"
            alt="Ícono de {{ item.nombre }}"
            onerror="this.src='data:image/svg+xml;utf8,<svg xmlns=%22http://www.w3.org/2000/svg%22 width=%2264%22 height=%2264%22><rect width=%2264%22 height=%2264%22 rx=%2214%22 fill=%22%231b2230%22/><text x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22%233b82f6%22 font-family=%22sans-serif%22 font-size=%2224%22 font-weight=%22bold%22>73</text></svg>'"
          />
          <div class="card-title">
            <h2>{{ item.nombre }}</h2>
            <div class="meta">{{ item.version }} · {{ item.plataforma }}</div>
          </div>
        </div>
        <p class="card-desc">{{ item.resumen }}</p>
        <div class="card-footer">
          <span>Ver detalles y descarga</span>
          <span>→</span>
        </div>
      </article>
      {% endfor %}
    </div>
  </main>

  <div class="backdrop" id="modalBackdrop" onclick="cerrarSiFondo(event)">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="modalTitulo">
      <button class="close-btn" onclick="cerrarModal()" aria-label="Cerrar">✕</button>
      <div class="modal-header">
        <img id="modalIcono" src="" alt="" />
        <div>
          <h2 id="modalTitulo"></h2>
          <div class="meta" id="modalMeta"></div>
        </div>
      </div>
      <p class="modal-desc" id="modalDesc"></p>
      <ul class="modal-list" id="modalDetalles"></ul>
      <div class="smartscreen-note">
        <strong>Aviso en Windows:</strong> Al no contar con firma digital comercial, SmartScreen o el navegador pueden pedir confirmación al descargar o ejecutar (<em>Conservar</em> / <em>Más información → Ejecutar de todas formas</em>).
      </div>
      <div class="actions">
        <a id="btnDescarga" class="btn btn-download" href="#" target="_blank" rel="noopener">⬇ Descargar .exe</a>
        <a id="btnRelease" class="btn btn-secondary" href="#" target="_blank" rel="noopener">Release</a>
        <a id="btnGithub" class="btn btn-secondary" href="#" target="_blank" rel="noopener">GitHub</a>
      </div>
    </div>
  </div>

  <footer>
    Hangar73 · Herramientas de escritorio desarrolladas por Lenete Games
  </footer>

  <script>
    const backdrop = document.getElementById("modalBackdrop");

    function abrirModal(item) {
      document.getElementById("modalIcono").src = item.icono;
      document.getElementById("modalIcono").alt = "Ícono de " + item.nombre;
      document.getElementById("modalTitulo").textContent = item.nombre;
      document.getElementById("modalMeta").textContent = item.version + " · " + item.plataforma;
      document.getElementById("modalDesc").textContent = item.resumen;

      const ul = document.getElementById("modalDetalles");
      ul.innerHTML = "";
      (item.detalles || []).forEach(texto => {
        const li = document.createElement("li");
        li.textContent = texto;
        ul.appendChild(li);
      });

      document.getElementById("btnDescarga").href = item.descarga_url;
      document.getElementById("btnRelease").href = item.release_url || item.github_url;
      document.getElementById("btnGithub").href = item.github_url;

      backdrop.classList.add("open");
    }

    function cerrarModal() {
      backdrop.classList.remove("open");
    }

    function cerrarSiFondo(e) {
      if (e.target === backdrop) cerrarModal();
    }

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") cerrarModal();
    });
  </script>
</body>
</html>
"""


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def home(path):
    apps = cargar_apps()
    return render_template_string(HTML_TEMPLATE, apps=apps)


if __name__ == "__main__":
    app.run(debug=True, port=5000)