// Botón "Ver detalles": llena el modal con los datos de la tarjeta y lo abre
document.querySelectorAll('.btn-detalles').forEach(function (boton) {
  boton.addEventListener('click', function () {
    document.getElementById('modalTitulo').textContent = boton.dataset.nombre;
    document.getElementById('modalMemoria').textContent = boton.dataset.memoria;
    document.getElementById('modalNucleos').textContent = boton.dataset.nucleos;
    document.getElementById('modalConsumo').textContent = boton.dataset.consumo;
    document.getElementById('modalPrecio').textContent = boton.dataset.precio;
    new bootstrap.Modal(document.getElementById('modalDetalles')).show();
  });
});

// Botón "Me interesa": muestra una alerta del navegador
document.querySelectorAll('.btn-interes').forEach(function (boton) {
  boton.addEventListener('click', function () {
    alert('Agregaste la ' + boton.dataset.nombre + ' a tu lista de interés.');
  });
});

// Formulario de contacto: avisa si el mensaje es muy corto antes de enviarlo
var formulario = document.getElementById('formContacto');
if (formulario) {
  formulario.addEventListener('submit', function (evento) {
    var mensaje = formulario.querySelector('textarea').value.trim();
    if (mensaje.length < 10) {
      evento.preventDefault();   // detiene el envío
      alert('El mensaje debe tener al menos 10 caracteres.');
    }
  });
}
