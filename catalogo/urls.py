from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('tarjetas/', views.tarjetas, name='tarjetas'),
    path('noticias/', views.noticias, name='noticias'),
    path('noticias/<int:pk>/', views.noticia_detalle, name='noticia_detalle'),
    path('privacidad/', views.privacidad, name='privacidad'),
    path('contacto/', views.contacto, name='contacto'),
]
