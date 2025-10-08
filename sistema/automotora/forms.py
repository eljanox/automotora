
from django import forms
from .models import Vehiculo # <--- Nuevo Modelo

class VehiculoForm(forms.ModelForm): # <--- Formulario Renombrado
    class Meta:
        model = Vehiculo # <--- Modelo Actualizado
        fields = '__all__'