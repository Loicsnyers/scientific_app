"""
scientific_app/forms.py
Django Form – valideert de invoer van de gebruiker vóór de berekening.
"""
from django import forms
from .models import BmiBerekening


class BmiBmrForm(forms.ModelForm):
    """
    ModelForm gebaseerd op BmiBerekening.
    Toont alleen de input-velden; output-velden worden ingevuld door views.py.
    """

    class Meta:
        model  = BmiBerekening
        fields = ['gewicht_kg', 'lengte_cm', 'leeftijd', 'geslacht', 'activiteitsniveau']
        widgets = {
            'gewicht_kg': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'bijv. 75',
                'min': '20', 'max': '300', 'step': '0.1',
            }),
            'lengte_cm': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'bijv. 175',
                'min': '100', 'max': '250', 'step': '0.1',
            }),
            'leeftijd': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'bijv. 30',
                'min': '5', 'max': '120',
            }),
            'geslacht': forms.Select(attrs={'class': 'form-select'}),
            'activiteitsniveau': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'gewicht_kg':        'Gewicht (kg)',
            'lengte_cm':         'Lengte (cm)',
            'leeftijd':          'Leeftijd (jaren)',
            'geslacht':          'Geslacht',
            'activiteitsniveau': 'Activiteitsniveau',
        }
