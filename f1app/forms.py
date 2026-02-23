from django import forms
from django.forms import inlineformset_factory
from .models import Escuderia, Piloto

class EscuderiaForm(forms.ModelForm):
    class Meta:
        model = Escuderia
        fields = ['nombre', 'director', 'any_fundacion']
        labels = {
            'nombre': 'Nom',
            'director': 'Director',
            'any_fundacion': 'Any fundació',
        }

# 2 pilots per defecte
PilotoFormSet = inlineformset_factory(
    Escuderia,
    Piloto,
    fields=('nombre',),
    extra=2,
    can_delete=True  # permet esborrar pilots si vols (opcional, però útil)
)
