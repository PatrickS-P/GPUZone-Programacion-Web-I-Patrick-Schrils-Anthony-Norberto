from django.db import models
from django.templatetags.static import static
from django.utils import timezone


class Tarjeta(models.Model):
    """Una tarjeta gráfica del catálogo. Se edita desde /admin."""
    MARCAS = [('NVIDIA', 'NVIDIA'), ('AMD', 'AMD'), ('Intel', 'Intel')]

    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=10, choices=MARCAS)
    memoria_gb = models.PositiveIntegerField('Memoria (GB)')
    tipo_memoria = models.CharField('Tipo de memoria', max_length=20, default='GDDR6')
    nucleos = models.CharField('Núcleos', max_length=50)
    consumo_w = models.PositiveIntegerField('Consumo (W)')
    precio = models.DecimalField('Precio (USD)', max_digits=8, decimal_places=2)
    descripcion = models.TextField('Descripción', blank=True)
    imagen = models.ImageField(upload_to='tarjetas/', blank=True)
    destacada = models.BooleanField('Destacada en inicio', default=False)

    class Meta:
        verbose_name = 'Tarjeta gráfica'
        verbose_name_plural = 'Tarjetas gráficas'
        ordering = ['-precio']

    def __str__(self):
        return f'{self.marca} {self.nombre}'

    def imagen_o_defecto(self):
        # Si no se subió imagen, se muestra una imagen genérica
        return self.imagen.url if self.imagen else static('img/gpu-placeholder.svg')


class Articulo(models.Model):
    """Noticia o artículo del sitio. Se edita desde /admin."""
    titulo = models.CharField(max_length=150)
    resumen = models.CharField(max_length=250)
    contenido = models.TextField()
    fecha = models.DateField(default=timezone.localdate)
    fuente = models.CharField('Fuente', max_length=60, blank=True)  
    url_fuente = models.URLField('Enlace a la noticia original', blank=True)

    class Meta:
        verbose_name = 'Artículo'
        verbose_name_plural = 'Artículos'
        ordering = ['-fecha', '-id']

    def __str__(self):
        return self.titulo
