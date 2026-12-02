from django import forms
from .models import Reporte

class ReporteForm(forms.ModelForm):
    class Meta:
        model = Reporte
        fields = ['titulo','descripcion','ubicacion','categoria']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows':4}),
            'titulo': forms.TextInput(attrs={'placeholder':'Ej.: Luminaria apagada'}),
            'ubicacion': forms.TextInput(attrs={'placeholder':'Calle y referencia'}),
        }

class EstadoForm(forms.ModelForm):
    class Meta:
        model = Reporte
        fields = ['estado']
