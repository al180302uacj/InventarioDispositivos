from django import forms
from .models import dispositivo

class DispositivoForm(forms.ModelForm):
    imagen = forms.ImageField(required=False, label="Subir imagen")

    class Meta:
        model = dispositivo
        fields = '__all__'
        widgets = {
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'service_tag': forms.TextInput(attrs={'class': 'form-control'}),
            'otro': forms.TextInput(attrs={'class': 'form-control'}),
            'ubicacion': forms.TextInput(attrs={'class': 'form-control'}),
            'departamento': forms.TextInput(attrs={'class': 'form-control'}),
            'sistema_operativo': forms.TextInput(attrs={'class': 'form-control'}),
            'version_windows': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo_dispositivo': forms.TextInput(attrs={'class': 'form-control'}),
            'condicion': forms.TextInput(attrs={'class': 'form-control'}),
            'adquisicion': forms.TextInput(attrs={'class': 'form-control'}),
            'bel_control_tag': forms.TextInput(attrs={'class': 'form-control'}),
            'foto_url': forms.URLInput({'class': 'form-control', 'readonly': True}),
        }