# GPU Zone — Trabajo Final (Django)

Sitio web sobre **tarjetas gráficas** hecho con Django, HTML, CSS, Bootstrap, JavaScript y Python.

## Cómo ejecutarlo (PowerShell, Windows)

El repositorio ya incluye la base de datos (`db.sqlite3`) y las imágenes subidas (`media/`), así que **no hace falta crear el superusuario ni cargar datos**: todo viene listo.

```powershell
cd gpuzone
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
```

- Sitio: http://127.0.0.1:8000/
- Login: http://127.0.0.1:8000/login/ (te lleva al admin)
- Admin: http://127.0.0.1:8000/admin/

## Usuario administrador

- Usuario: `<escribir usuario>`
- Contraseña: `<escribir contraseña>`

## Notas

- El formulario de contacto envía los correos según el bloque `MAILERS` de `config/settings.py`. Si usa `console`, el mensaje solo se imprime en la terminal donde corre `runserver`.
- Las noticias de ejemplo incluyen la fuente y el enlace a la noticia original (campos `fuente` y `url_fuente` del modelo `Articulo`). Se pueden agregar y editar desde el admin.
- Si algún día se borra la base de datos, se puede recrear con `python manage.py migrate`, `python manage.py cargar_datos` y `python manage.py createsuperuser`.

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
| Contacto que envía correos + redes sociales | `catalogo/views.py`, `catalogo/forms.py`, `templates/includes/redes.html` |
| Login con templates de Django | `templates/registration/login.html`, `config/urls.py` |
| Admin editable, `list_display`, español | `catalogo/admin.py`, `LANGUAGE_CODE` en `config/settings.py` |
