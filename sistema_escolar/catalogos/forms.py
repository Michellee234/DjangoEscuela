from django import forms
from catalogos.models import Carrera, Materia, Grupo


class CarreraForm(forms.ModelForm):
    class Meta:
        model = Carrera
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in iter(self.fields):
            self.fields[field].widget.attrs.update({'class': 'form-control'})

class MateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in iter(self.fields):
            self.fields[field].widget.attrs.update({'class': 'form-control'})   

class GrupoForm(forms.ModelForm):
    class Meta:
        model = Grupo
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in iter(self.fields):
            self.fields[field].widget.attrs.update({'class': 'form-control'})

class AsignarMateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = ('grupos',)
        widgets = {'grupos': forms.CheckboxSelectMultiple}
