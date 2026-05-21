from django.contrib import admin
from .models import BmiBerekening


@admin.register(BmiBerekening)
class BmiBerekeningAdmin(admin.ModelAdmin):
    list_display  = ('bmi', 'bmi_categorie', 'gewicht_kg', 'lengte_cm',
                     'leeftijd', 'geslacht', 'dagelijkse_calorieen', 'aangemaakt_op')
    list_filter   = ('bmi_categorie', 'geslacht', 'activiteitsniveau')
    search_fields = ('bmi_categorie',)
    readonly_fields = ('bmi', 'bmi_categorie', 'bmr', 'dagelijkse_calorieen', 'aangemaakt_op')
