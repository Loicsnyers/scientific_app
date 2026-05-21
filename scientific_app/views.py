"""
scientific_app/views.py
Stap 7 & 18: De V in MVT – ontvangt HTTP-requests, voert de formule uit,
             slaat het resultaat op in de database en geeft het terug aan de template.
"""
from django.shortcuts import render, redirect
from .forms import BmiBmrForm
from .models import BmiBerekening


# ---------------------------------------------------------------------------
# Hulpfunctie: de formule (zelfde logica als bmi_bmr_formula.py, stap 4)
# ---------------------------------------------------------------------------
def bereken_bmi_bmr(gewicht_kg: float, lengte_cm: float, leeftijd: int,
                    geslacht: str, activiteitsniveau: str) -> dict:
    """
    BMI  = gewicht (kg) / lengte (m)²
    BMR  = Harris-Benedict vergelijking
    TDEE = BMR × activiteitsfactor (PAL)
    """
    # --- Output 1: BMI ---
    lengte_m = lengte_cm / 100
    bmi = round(gewicht_kg / (lengte_m ** 2), 2)

    if bmi < 18.5:
        bmi_categorie = "Ondergewicht"
    elif bmi < 25.0:
        bmi_categorie = "Normaal gewicht"
    elif bmi < 30.0:
        bmi_categorie = "Overgewicht"
    else:
        bmi_categorie = "Obesitas"

    # --- Output 2: BMR (Harris-Benedict) ---
    if geslacht == "man":
        bmr = round(88.362 + (13.397 * gewicht_kg) + (4.799 * lengte_cm) - (5.677 * leeftijd), 1)
    else:
        bmr = round(447.593 + (9.247 * gewicht_kg) + (3.098 * lengte_cm) - (4.330 * leeftijd), 1)

    # --- Output 3: Dagelijkse caloriebehoefte (TDEE) ---
    pal_factoren = {
        'weinig':      1.2,
        'licht':       1.375,
        'matig':       1.55,
        'actief':      1.725,
        'zeer_actief': 1.9,
    }
    pal = pal_factoren.get(activiteitsniveau, 1.55)
    dagelijkse_calorieen = round(bmr * pal, 1)

    return {
        'bmi': bmi,
        'bmi_categorie': bmi_categorie,
        'bmr': bmr,
        'dagelijkse_calorieen': dagelijkse_calorieen,
    }


# ---------------------------------------------------------------------------
# View 1: Startpagina met het invoerformulier (GET) en verwerking (POST)
# ---------------------------------------------------------------------------
def index(request):
    """
    GET  → toon het lege formulier
    POST → valideer, bereken, sla op, redirect naar resultaat
    """
    if request.method == 'POST':
        form = BmiBmrForm(request.POST)
        if form.is_valid():
            # Haal validated inputs op (nog niet opslaan → commit=False)
            berekening = form.save(commit=False)

            # Voer de formule uit
            resultaat = bereken_bmi_bmr(
                gewicht_kg=berekening.gewicht_kg,
                lengte_cm=berekening.lengte_cm,
                leeftijd=berekening.leeftijd,
                geslacht=berekening.geslacht,
                activiteitsniveau=berekening.activiteitsniveau,
            )

            # Schrijf outputs in het model-object
            berekening.bmi                = resultaat['bmi']
            berekening.bmi_categorie      = resultaat['bmi_categorie']
            berekening.bmr                = resultaat['bmr']
            berekening.dagelijkse_calorieen = resultaat['dagelijkse_calorieen']

            # Sla alles op in de SQLite-database
            berekening.save()

            # Redirect naar de resultatenpagina (PRG-patroon)
            return redirect('resultaat', pk=berekening.pk)
    else:
        form = BmiBmrForm()

    return render(request, 'scientific_app/index.html', {'form': form})


# ---------------------------------------------------------------------------
# View 2: Resultatenpagina
# ---------------------------------------------------------------------------
def resultaat(request, pk):
    """Haal de opgeslagen berekening op uit de DB en toon de outputs."""
    berekening = BmiBerekening.objects.get(pk=pk)

    # Kleurcode op basis van BMI-categorie
    kleur_map = {
        'Ondergewicht':   '#3b82f6',   # blauw
        'Normaal gewicht': '#22c55e',  # groen
        'Overgewicht':    '#f59e0b',   # oranje
        'Obesitas':       '#ef4444',   # rood
    }
    bmi_kleur = kleur_map.get(berekening.bmi_categorie, '#6b7280')

    context = {
        'b': berekening,
        'bmi_kleur': bmi_kleur,
    }
    return render(request, 'scientific_app/resultaat.html', context)


# ---------------------------------------------------------------------------
# View 3: Geschiedenis – alle berekeningen uit de DB
# ---------------------------------------------------------------------------
def geschiedenis(request):
    """Toon alle eerder uitgevoerde berekeningen (uit de SQLite-database)."""
    berekeningen = BmiBerekening.objects.all()
    return render(request, 'scientific_app/geschiedenis.html', {'berekeningen': berekeningen})
