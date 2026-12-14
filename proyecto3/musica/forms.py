from django import forms
from musica.models import Vinilos

class FormVinilos(forms.Form):
    LARGO_CODIGO=9
    VALIDADOR_CODIGO=37
    id_vinilo=forms.CharField(widget=forms.HiddenInput)
    cantidad=forms.IntegerField(min_value=1, max_value=10)
    codigo=forms.CharField(required=False)

    id_vinilo.widget.attrs['class'] = 'form-control'
    cantidad.widget.attrs['class'] = 'form-control'
    codigo.widget.attrs['class'] = 'form-control'

    def clean_cantidad(self):
        id_vinilo = self.cleaned_data['id_vinilo']
        cantidad = self.cleaned_data['cantidad']

        vinilo = Vinilos.objects.get(id=id_vinilo)
        if cantidad > vinilo.stock:
            raise forms.ValidationError("No hay tanto stock disponible")

        return cantidad

    def clean_codigo(self):
        codigo = self.cleaned_data['codigo']
        if codigo == "": return codigo

        codigoErroneo = False
        if len(codigo) != self.LARGO_CODIGO: codigoErroneo = True
        if not codigo.isnumeric(): codigoErroneo = True

        suma = 0
        for c in codigo:
            suma += int(c)

        if suma != self.VALIDADOR_CODIGO: codigoErroneo = True

        if codigoErroneo:
            raise forms.ValidationError("Codigo incorrecto")

        return codigo