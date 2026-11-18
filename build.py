"""
Generador estático de la web de Lola Casares.

Uso:  python build.py
Lee las páginas de src/pages/*.html y genera:
  - /index.html (portada) y /<slug>/index.html (resto de páginas)
  - /sitemap.xml
Cada página fuente empieza con una cabecera "clave: valor", una línea '---' y el contenido HTML del <main>.
Claves: slug, title, description, breadcrumb, service (opcional), order (orden en sitemap), priority
El marcado FAQPage se genera automáticamente a partir de los bloques <details><summary>.
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src" / "pages"
SITE = "https://lolacasares.es"
PHONE = "+34659689824"
PHONE_TXT = "659 68 98 24"
EMAIL = "abogada@lolacasares.es"
TODAY = datetime.date.today().isoformat()

NAV = [
    ("/#servicios", "Servicios"),
    ("/sobre-mi/", "Sobre mí"),
    ("/como-trabajo/", "Cómo trabajo"),
    ("/preguntas-frecuentes/", "Preguntas"),
]
SERVICES = [
    ("/abogada-divorcio-malaga/", "Divorcio y separación"),
    ("/custodia-hijos-malaga/", "Custodia de los hijos"),
    ("/pension-alimentos-malaga/", "Pensión de alimentos"),
    ("/modificacion-medidas-malaga/", "Modificación de medidas"),
]

ORG_ID = f"{SITE}/#despacho"
PERSON_ID = f"{SITE}/#lola"

ORG_GRAPH = [
    {
        "@type": "LegalService",
        "@id": ORG_ID,
        "name": "Lola Casares · Abogada de Familia",
        "url": f"{SITE}/",
        "telephone": PHONE,
        "email": EMAIL,
        "priceRange": "€€",
        "address": {"@type": "PostalAddress", "addressLocality": "Málaga",
                    "addressRegion": "Málaga", "addressCountry": "ES"},
        "areaServed": [{"@type": "City", "name": "Málaga"},
                       {"@type": "AdministrativeArea", "name": "Provincia de Málaga"}],
        "founder": {"@id": PERSON_ID},
        "knowsAbout": ["Derecho de Familia", "Divorcio", "Separación", "Custodia compartida",
                       "Pensión de alimentos", "Modificación de medidas", "Derecho Civil", "Derecho Penal"],
        "availableLanguage": "es",
    },
    {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "Lola Casares",
        "jobTitle": "Abogada de Familia",
        "url": f"{SITE}/sobre-mi/",
        "worksFor": {"@id": ORG_ID},
        "memberOf": {"@type": "Organization", "name": "Ilustre Colegio de Abogados de Málaga",
                     "url": "https://www.icamalaga.es/"},
    },
    {
        "@type": "WebSite",
        "@id": f"{SITE}/#web",
        "url": f"{SITE}/",
        "name": "Lola Casares · Abogada de Familia",
        "inLanguage": "es-ES",
        "publisher": {"@id": ORG_ID},
    },
]


def parse(path):
    text = path.read_text(encoding="utf-8")
    head, body = re.split(r"^---\s*$", text, maxsplit=1, flags=re.M)
    meta = {}
    for line in head.strip().splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, body.strip()


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def url_for(slug):
    return f"{SITE}/" if not slug else f"{SITE}/{slug}/"


def schema_for(meta, body):
    slug = meta.get("slug", "")
    url = url_for(slug)
    graph = list(ORG_GRAPH) if not slug else []
    graph.append({
        "@type": "WebPage", "@id": f"{url}#webpage", "url": url,
        "name": meta["title"], "description": meta["description"],
        "inLanguage": "es-ES", "isPartOf": {"@id": f"{SITE}/#web"},
        "about": {"@id": ORG_ID},
    })
    if slug:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": meta.get("breadcrumb", meta["title"]), "item": url},
            ],
        })
    if meta.get("service"):
        graph.append({
            "@type": "Service", "name": meta["service"], "serviceType": meta["service"],
            "url": url, "provider": {"@id": ORG_ID},
            "areaServed": {"@type": "City", "name": "Málaga"},
        })
    faqs = re.findall(r"<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>", body, flags=re.S)
    if faqs:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": strip_tags(q),
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def nav_html(slug):
    items = []
    for href, label in NAV:
        current = ' aria-current="page"' if href.strip("/") == slug and slug else ""
        items.append(f'<a href="{href}"{current}>{label}</a>')
    items.append('<a href="/contacto/" class="btn btn-small"'
                 + (' aria-current="page"' if slug == "contacto" else "") + ">Contacto</a>")
    return "\n        ".join(items)


def breadcrumb_html(meta):
    if not meta.get("slug"):
        return ""
    return (f'<nav class="breadcrumb container" aria-label="Ruta de navegación">'
            f'<a href="/">Inicio</a> <span aria-hidden="true">›</span> '
            f'<span aria-current="page">{meta.get("breadcrumb", meta["title"])}</span></nav>')


def render(meta, body):
    slug = meta.get("slug", "")
    url = url_for(slug)
    services_footer = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in SERVICES)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{meta["title"]}</title>
  <meta name="description" content="{meta["description"]}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="author" content="Lola Casares">
  <meta name="theme-color" content="#1e3344">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_ES">
  <meta property="og:site_name" content="Lola Casares · Abogada de Familia">
  <meta property="og:title" content="{meta["title"]}">
  <meta property="og:description" content="{meta["description"]}">
  <meta property="og:url" content="{url}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
  <script type="application/ld+json">
{schema_for(meta, body)}
  </script>
</head>
<body>
  <!-- Archivo generado por build.py a partir de src/pages. No editar directamente. -->
  <header class="header">
    <div class="container nav">
      <a href="/" class="logo" aria-label="Lola Casares, Abogada - Inicio">Lola Casares<span>Abogada</span></a>
      <button class="menu-btn" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-principal" onclick="this.setAttribute('aria-expanded', document.body.classList.toggle('menu-open'))">☰</button>
      <nav class="menu" id="menu-principal" aria-label="Menú principal">
        {nav_html(slug)}
      </nav>
    </div>
  </header>
  {breadcrumb_html(meta)}
  <main>
{body}
  </main>

  <footer class="footer">
    <div class="container footer-grid">
      <div>
        <p class="footer-brand">Lola Casares</p>
        <p>Abogada de Familia en Málaga<br>Colegiada nº 6049 · ICAMálaga</p>
      </div>
      <div>
        <p class="footer-title">Servicios</p>
        <ul>{services_footer}</ul>
      </div>
      <div>
        <p class="footer-title">Contacto</p>
        <p><a href="tel:{PHONE}">{PHONE_TXT}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>Málaga · Cita previa</p>
      </div>
    </div>
    <div class="container footer-legal">
      <p>© {datetime.date.today().year} Lola Casares · Abogada de Familia en Málaga</p>
      <p><a href="/aviso-legal.html" rel="nofollow">Aviso legal</a> · <a href="/privacidad.html" rel="nofollow">Política de privacidad</a></p>
    </div>
  </footer>
</body>
</html>
"""


def main():
    pages = []
    for path in sorted(SRC.glob("*.html")):
        meta, body = parse(path)
        slug = meta.get("slug", "")
        out = ROOT / "index.html" if not slug else ROOT / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(meta, body), encoding="utf-8")
        pages.append((int(meta.get("order", 50)), url_for(slug), meta.get("priority", "0.7")))
        print("OK", out.relative_to(ROOT))

    urls = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>"
        for _, u, p in sorted(pages))
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8")
    print("OK sitemap.xml")


if __name__ == "__main__":
    main()
