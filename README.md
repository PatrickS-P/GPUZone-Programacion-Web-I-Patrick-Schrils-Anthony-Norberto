# GPU Zone — Trabajo Final (Django)

Sitio web sobre **tarjetas gráficas** hecho con Django, HTML, CSS, Bootstrap, JavaScript y Python.

## Cómo ejecutarlo (PowerShell, Windows)
```powershell
cd gpuzone
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py cargar_datos        # carga tarjetas y artículos de ejemplo
python manage.py createsuperuser     # usuario administrador del equipo
python manage.py runserver
```
- Sitio: http://127.0.0.1:8000/
- Login: http://127.0.0.1:8000/login/ (te lleva al admin)
- Admin: http://127.0.0.1:8000/admin/

## Qué debe cambiar el equipo
| Qué | Dónde |
|---|---|
| Enlaces de redes sociales (ahora apuntan a la página principal de cada red) | `templates/includes/redes.html` |
| Correo que recibe los mensajes + correo real (Gmail) | `config/settings.py` (`CORREO_DESTINO` al final y el bloque `MAILERS` más arriba) |
| Imágenes de cada tarjeta | Admin → Tarjetas gráficas → campo Imagen |
| Precios y datos de ejemplo (son de lanzamiento, verifícalos) | Admin o `catalogo/management/commands/cargar_datos.py` |

> Mientras no configuren el correo real, los mensajes del formulario de contacto se imprimen en la terminal donde corre `runserver`.

## Dónde está cada requisito
| Requisito | Archivo |
|---|---|
| Home, políticas, contacto, noticias, listado desde la BD | `templates/catalogo/*.html`, `catalogo/views.py` |
| Header y footer iguales en todas las páginas (`extends` + `include`) | `templates/base.html`, `templates/includes/` |
| Barra de navegación, logo y frase | `templates/includes/header.html` |
| Icono de la página y metadatos SEO | `templates/base.html`, `static/img/favicon.*` |
| Carrusel, listas, imágenes responsivas | `templates/catalogo/inicio.html` |
| Estilos y efectos hover (.css separado) | `static/css/estilos.css` |
| Alertas y modal con JavaScript (.js separado) | `static/js/main.js` |
| Contacto que envía correos + redes | `catalogo/views.py`, `catalogo/forms.py` |
| Login con templates de Django | `templates/registration/login.html`, `config/urls.py` |
| Admin editable, `list_display`, español | `catalogo/admin.py`, `LANGUAGE_CODE` en settings |

## Subir a GitHub
```powershell
git init
git add .
git commit -m "Trabajo final GPU Zone"
git branch -M main
git remote add origin https://github.com/USUARIO/REPO.git
git push -u origin main
```
`db.sqlite3` está en `.gitignore`; quien clone el repo debe repetir `migrate`, `cargar_datos` y `createsuperuser`.
