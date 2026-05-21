"""
scientific_app/models.py
Stap 18: Model (de M in MVT) – slaat invoer + resultaten op in de SQLite database.
Fase 2: zelfde model, andere DATABASE-backend (Cloud SQL).
"""
from django.db import models


class BmiBerekening(models.Model):
    """Elke rij = één uitgevoerde BMI/BMR-berekening."""

    GESLACHT_KEUZES = [
        ('man', 'Man'),
        ('vrouw', 'Vrouw'),
    ]

    ACTIVITEIT_KEUZES = [
        ('weinig',      'Weinig of geen sport'),
        ('licht',       'Lichte sport (1-3 dagen/week)'),
        ('matig',       'Matige sport (3-5 dagen/week)'),
        ('actief',      'Intensieve sport (6-7 dagen/week)'),
        ('zeer_actief', 'Zeer intensief / fysiek werk'),
    ]

    # --- Inputs ---
    gewicht_kg        = models.FloatField(verbose_name='Gewicht (kg)')
    lengte_cm         = models.FloatField(verbose_name='Lengte (cm)')
    leeftijd          = models.PositiveIntegerField(verbose_name='Leeftijd (jaren)')
    geslacht          = models.CharField(max_length=10, choices=GESLACHT_KEUZES,
                                         verbose_name='Geslacht')
    activiteitsniveau = models.CharField(max_length=20, choices=ACTIVITEIT_KEUZES,
                                         default='matig', verbose_name='Activiteitsniveau')

    # --- Outputs (berekend in views.py, opgeslagen hier) ---
    bmi                = models.FloatField(verbose_name='BMI')
    bmi_categorie      = models.CharField(max_length=30, verbose_name='BMI Categorie')
    bmr                = models.FloatField(verbose_name='BMR (kcal/dag)')
    dagelijkse_calorieen = models.FloatField(verbose_name='Dagelijkse caloriebehoefte (kcal)')

    # --- Metadata ---
    aangemaakt_op = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'BMI Berekening'
        verbose_name_plural = 'BMI Berekeningen'
        ordering = ['-aangemaakt_op']

    def __str__(self):
        return f"BMI {self.bmi} ({self.bmi_categorie}) – {self.aangemaakt_op:%d/%m/%Y %H:%M}"
