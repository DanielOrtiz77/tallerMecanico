from django import forms
from tallerApp.models import (
    Cliente, Vehiculo, Servicio, ServicioRepuesto,
    Repuesto, TipoServicio, EstadoVehiculo
)

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['rut', 'nombre', 'apellido', 'telefono']


class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = ['patente', 'marca', 'modelo', 'anio', 'cliente', 'estado']


class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = ['vehiculo', 'tipo_servicio', 'descripcion', 'precio', 'precio_final', 'estado']


class ServicioRepuestoForm(forms.ModelForm):
    class Meta:
        model = ServicioRepuesto
        fields = ['repuesto', 'cantidad', 'precio_unitario']


class RepuestoForm(forms.ModelForm):
    class Meta:
        model = Repuesto
        fields = ['nombre', 'descripcion', 'cantidad_stock', 'foto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control-custom', 'required': True}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control-custom', 'rows': 3}),
            'cantidad_stock': forms.NumberInput(attrs={'class': 'form-control-custom', 'required': True, 'min': 0}),
            'foto': forms.FileInput(attrs={'class': 'form-control-custom', 'accept': 'image/*'}),
        }


class TipoServicioForm(forms.ModelForm):
    class Meta:
        model = TipoServicio
        fields = ['nombre']


class EstadoVehiculoForm(forms.ModelForm):
    class Meta:
        model = EstadoVehiculo
        fields = ['nombre']
