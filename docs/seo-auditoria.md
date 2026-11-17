# Auditoría SEO – versión actual (17/11/2026)

## ✅ Lo que ya está bien
- `lang="es"`, `viewport` y HTML semántico (`header`, `nav`, `main`, `section`, `footer`)
- Título con palabra clave y ciudad: "Lola Casares | Abogada de Familia en Málaga"
- Meta description, canonical y Open Graph básicos
- Datos estructurados (JSON-LD) de despacho de abogados
- Teléfono y email enlazables (`tel:`, `mailto:`)
- Web estática muy ligera, por lo que cargará rápido
- Páginas legales con `noindex`

## ⚠️ Problemas detectados

### Prioridad alta
| # | Problema | Solución |
|---|---|---|
| 1 | **El H1 no contiene la palabra clave** ("Te acompaño en los momentos que más importan") | H1 que incluya "Abogada de familia en Málaga"; la frase emocional pasa a subtítulo |
| 2 | **Una sola página para todo**: Google no puede posicionar búsquedas concretas como "abogada divorcio Málaga" o "custodia compartida Málaga" | Crear una página por servicio principal (divorcio, custodia, pensiones, modificación de medidas) con contenido propio de al menos 600 palabras |
| 3 | **Faltan `robots.txt` y `sitemap.xml`** | Crearlos y dar de alta la web en Google Search Console |
| 4 | **Sin perfil de Google Business**: es lo que más pesa en búsquedas locales ("abogada familia cerca de mí") | Crear la ficha como "empresa de servicio a domicilio" (no exige mostrar la dirección) con la web enlazada |
| 5 | **Contenido escaso** (~700 palabras en total) | Ampliar "Sobre mí" con una trayectoria real y desarrollar los servicios |

### Prioridad media
| # | Problema | Solución |
|---|---|---|
| 6 | El JSON-LD usa solo `Attorney` y no incluye a la persona, el colegio, el horario ni el área geográfica | Usar `LegalService` + `Person` (con `memberOf` del ICAMálaga), `areaServed` con Málaga y provincia, y `openingHours` |
| 7 | Las preguntas frecuentes no tienen marcado `FAQPage` | Añadir el JSON-LD correspondiente |
| 8 | Falta `og:image`, `og:locale` y la tarjeta de Twitter: al compartir por WhatsApp no sale imagen | Crear una imagen para compartir de 1200×630 con el logotipo |
| 9 | Falta el favicon | Generarlo a partir del logotipo |
| 10 | Google Fonts bloquea la carga y falta el `preconnect` a fonts.gstatic.com | Alojar las fuentes en la propia web (mejora la velocidad y el RGPD) |
| 11 | Los H2 son genéricos ("Áreas de práctica", "Sobre mí") | Usar H2 descriptivos: "Servicios de Derecho de Familia en Málaga" |
| 12 | La meta description es algo larga (~175 caracteres) | Dejarla en unos 150–155 |

### Prioridad baja
- El botón del menú móvil no tiene `aria-expanded` (accesibilidad, que también cuenta para la calidad).
- Los emojis de la sección de contacto se leen en voz alta en lectores de pantalla; usar iconos SVG con `aria-hidden`.
- Falta `<meta name="theme-color">`.
- El año del pie está escrito a mano; se puede dejar o automatizarlo.

## 🔜 Dependen de datos pendientes
- **Dirección**: imprescindible para el NAP (nombre, dirección y teléfono idénticos en la web, Google y los directorios) y para el aviso legal.
- **Corregir los directorios antiguos** (foroempresarial, abogados.top, páginasamarillas…): siguen mostrando el teléfono fijo y la dirección antigua. Esa incoherencia perjudica el SEO local.
- **Fotos**: con nombre de archivo descriptivo (`lola-casares-abogada-familia-malaga.jpg`), texto alternativo, en formato WebP y con tamaño ajustado.
- **Opiniones** en Google Business: factor clave en el ranking local.
