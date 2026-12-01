from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactoForm
from .models import Articulo, Tarjeta


def inicio(request):
    return render(request, 'catalogo/inicio.html', {
        'destacadas': Tarjeta.objects.filter(destacada=True)[:4],
        'articulos': Articulo.objects.all()[:3],
    })


def tarjetas(request):
    marca = request.GET.get('marca')          # filtro opcional: /tarjetas/?marca=AMD
    lista = Tarjeta.objects.all()
    if marca:
        lista = lista.filter(marca=marca)
    return render(request, 'catalogo/tarjetas.html', {
        'tarjetas': lista, 'marca': marca, 'marcas': [m[0] for m in Tarjeta.MARCAS],
    })


def noticias(request):
    return render(request, 'catalogo/noticias.html', {'articulos': Articulo.objects.all()})


def noticia_detalle(request, pk):
    return render(request, 'catalogo/noticia_detalle.html', {'a': get_object_or_404(Articulo, pk=pk)})


def privacidad(request):
    return render(request, 'catalogo/privacidad.html')


def contacto(request):
    form = ContactoForm(request.POST or None)   # vacío en GET, con datos en POST
    if form.is_valid():
        d = form.cleaned_data
        try:
            send_mail(
                f"[GPU Zone] {d['asunto']}",
                f"De: {d['nombre']} <{d['correo']}>\n\n{d['mensaje']}",
                settings.DEFAULT_FROM_EMAIL,
                [settings.CORREO_DESTINO],
            )
            messages.success(request, '¡Mensaje enviado! Te responderemos pronto.')
        except Exception:
            messages.error(request, 'No pudimos enviar el mensaje. Revisa la configuración del correo.')
        return redirect('contacto')
    return render(request, 'catalogo/contacto.html', {'form': form})
