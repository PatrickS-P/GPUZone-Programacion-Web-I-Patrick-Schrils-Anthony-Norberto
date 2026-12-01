from django import forms


class ContactoForm(forms.Form):
    """Formulario de la página de contacto."""
    nombre = forms.CharField(max_length=80, widget=forms.TextInput(attrs={'class': 'form-control'}))
    correo = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    asunto = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    mensaje = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))
