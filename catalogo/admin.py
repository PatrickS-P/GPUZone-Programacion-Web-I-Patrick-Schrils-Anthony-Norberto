from django.contrib import admin
from .models import Articulo, Tarjeta

admin.site.site_header = 'Administración de GPU Zone'
admin.site.site_title = 'GPU Zone'


@admin.register(Tarjeta)
class TarjetaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'marca', 'memoria_gb', 'consumo_w', 'precio', 'destacada')
    list_filter = ('marca', 'destacada')
    search_fields = ('nombre', 'descripcion')
    list_editable = ('precio', 'destacada')    # se editan directo en la lista


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha')
    search_fields = ('titulo', 'contenido')
