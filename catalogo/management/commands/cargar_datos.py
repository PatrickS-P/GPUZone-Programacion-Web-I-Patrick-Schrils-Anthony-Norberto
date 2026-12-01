from django.core.management.base import BaseCommand
from catalogo.models import Articulo, Tarjeta

# nombre, marca, GB, tipo de memoria, núcleos, consumo (W), precio de lanzamiento (USD), descripción, destacada
TARJETAS = [
    ('GeForce RTX 5090', 'NVIDIA', 32, 'GDDR7', '21.760 núcleos CUDA', 575, 1999, 'La más potente de la gama: ideal para 4K y creación de contenido.', True),
    ('GeForce RTX 5080', 'NVIDIA', 16, 'GDDR7', '10.752 núcleos CUDA', 360, 999, 'Gran rendimiento para jugar en 4K con ray tracing.', True),
    ('GeForce RTX 5070', 'NVIDIA', 12, 'GDDR7', '6.144 núcleos CUDA', 250, 549, 'Equilibrio entre precio y potencia para 1440p.', False),
    ('GeForce RTX 4060', 'NVIDIA', 8, 'GDDR6', '3.072 núcleos CUDA', 115, 299, 'Opción eficiente y económica para 1080p.', False),
    ('Radeon RX 9070 XT', 'AMD', 16, 'GDDR6', '4.096 procesadores de flujo', 304, 599, 'La gama alta de AMD para 1440p y 4K.', True),
    ('Radeon RX 9070', 'AMD', 16, 'GDDR6', '3.584 procesadores de flujo', 220, 549, 'Mucha memoria y buen consumo para 1440p.', False),
    ('Radeon RX 7600', 'AMD', 8, 'GDDR6', '2.048 procesadores de flujo', 165, 269, 'Entrada accesible al gaming en 1080p.', False),
    ('Arc B580', 'Intel', 12, 'GDDR6', '20 núcleos Xe', 190, 249, 'Buena cantidad de memoria a un precio bajo.', True),
]

# título, resumen, contenido, fecha, fuente, enlace a la noticia original
ARTICULOS = [
    ('NVIDIA niega que vaya a descontinuar la GeForce RTX 5090',
     'Un directivo de NVIDIA aseguró que la tarjeta sigue en producción, aunque el stock es escaso.',
     'Jeff Fisher, responsable de la división de consumo de NVIDIA, dijo en una entrevista en Taipéi que la empresa no detendrá la producción de la RTX 5090 ni de otras GeForce. Respondía a rumores de que NVIDIA redirigiría ese chip hacia productos profesionales y de inteligencia artificial.\n\nLa tarjeta había desaparecido por un tiempo de la tienda web de NVIDIA en EE. UU. y volvió con su precio sugerido de US$ 1.999, pero sin stock. Fisher reconoció que el suministro sigue limitado, y por eso los precios en tiendas están muy por encima del sugerido.',
     '2026-10-19', 'KitGuru',
     'https://www.kitguru.net/components/graphic-cards/joao-silva/nvidia-denies-geforce-rtx-5090-cancellation-rumours/'),
    ('AMD planearía otra subida de precios de las Radeon en noviembre',
     'Un reporte indica que subirían los paquetes de GPU y memoria GDDR6 que AMD vende a sus socios.',
     'Según reportes que circularon a finales de octubre, AMD le habría comunicado a sus socios fabricantes un nuevo aumento de precio para los paquetes de GPU y memoria GDDR6. La causa sería el alza en el costo de la memoria.\n\nAMD no lo ha confirmado y tampoco se han publicado porcentajes ni modelos afectados. Si se concreta, podría reflejarse en los precios de tienda durante la temporada de compras de fin de año.',
     '2026-10-31', 'HotHardware',
     'https://hothardware.com/news/amd-radeon-gpu-price-spike-q4-2026'),
    ('Un directivo de AMD rompe el récord mundial de frecuencia de una GPU',
     'Jack Huynh llevó una Radeon RX 9060 XT hasta 4.837 MHz.',
     'Jack Huynh, directivo de AMD, hizo funcionar una Radeon RX 9060 XT a 4.837 MHz y estableció un nuevo récord de frecuencia para una tarjeta gráfica. Según la prensa, lo logró durante la inauguración de una tienda en Estados Unidos.\n\nEl resultado quedó registrado en el museo de récords de overclocking SkatterBencher.',
     '2026-11-25', 'Wccftech',
     'https://wccftech.com/amd-jack-huynh-breaks-gpu-world-record-by-pushing-radeon-rx-9060-xt-to-a-whopping-4-837-ghz/'),
    ('La GeForce 8800 GTX cumple 20 años',
     'La primera GPU con CUDA de NVIDIA sentó las bases del cómputo con GPU actual.',
     'La GeForce 8800 GTX salió en 2006 con arquitectura Tesla, 128 núcleos y 768 MB de memoria GDDR3. Fue la primera tarjeta de NVIDIA compatible con CUDA.\n\nCUDA permitió usar la GPU para tareas más allá de los gráficos, y esa idea es la base de la plataforma de cómputo acelerado que hoy impulsa la inteligencia artificial.',
     '2026-11-05', 'Wccftech',
     'https://wccftech.com/nvidia-geforce-8800-gtx-turns-20/'),
]


class Command(BaseCommand):
    help = 'Carga tarjetas gráficas y artículos de ejemplo'

    def handle(self, *args, **opciones):
        for n, m, gb, tipo, nuc, w, precio, desc, dest in TARJETAS:
            Tarjeta.objects.update_or_create(nombre=n, defaults=dict(
                marca=m, memoria_gb=gb, tipo_memoria=tipo, nucleos=nuc,
                consumo_w=w, precio=precio, descripcion=desc, destacada=dest))
        for titulo, resumen, contenido, fecha, fuente, url in ARTICULOS:
            Articulo.objects.update_or_create(titulo=titulo, defaults=dict(
                resumen=resumen, contenido=contenido, fecha=fecha, fuente=fuente, url_fuente=url))
        self.stdout.write(self.style.SUCCESS('Datos de ejemplo cargados.'))
