"""
bmi_bmr_formula.py
------------------
Stap 4 & 5: Standalone Python script om de formule te testen VOOR de Django-integratie.

Formule (wetenschappelijke context – gezondheidswetenschap):
  - BMI  = gewicht (kg) / lengte (m)²
  - BMR  = Harris-Benedict vergelijking
            Man  : 88.362 + (13.397 × kg) + (4.799 × cm) − (5.677 × leeftijd)
            Vrouw: 447.593 + (9.247 × kg) + (3.098 × cm) − (4.330 × leeftijd)

Inputs  : gewicht_kg, lengte_cm, leeftijd, geslacht
Outputs : bmi (float), bmi_categorie (str), bmr (float), dagelijkse_calorieen (float)
"""


def bereken_bmi_bmr(gewicht_kg: float, lengte_cm: float, leeftijd: int, geslacht: str,
                    activiteitsniveau: str = "matig") -> dict:
    """
    Bereken BMI en BMR.

    Parameters
    ----------
    gewicht_kg        : float  – lichaamsgewicht in kilogram
    lengte_cm         : float  – lichaamslengte in centimeter
    leeftijd          : int    – leeftijd in jaren
    geslacht          : str    – 'man' of 'vrouw'
    activiteitsniveau : str    – 'weinig' | 'licht' | 'matig' | 'actief' | 'zeer_actief'

    Returns
    -------
    dict met bmi, bmi_categorie, bmr, dagelijkse_calorieen
    """
    # --- BMI ---
    lengte_m = lengte_cm / 100
    bmi = gewicht_kg / (lengte_m ** 2)

    if bmi < 18.5:
        bmi_categorie = "Ondergewicht"
    elif bmi < 25.0:
        bmi_categorie = "Normaal gewicht"
    elif bmi < 30.0:
        bmi_categorie = "Overgewicht"
    else:
        bmi_categorie = "Obesitas"

    # --- BMR (Harris-Benedict) ---
    if geslacht.lower() == "man":
        bmr = 88.362 + (13.397 * gewicht_kg) + (4.799 * lengte_cm) - (5.677 * leeftijd)
    else:
        bmr = 447.593 + (9.247 * gewicht_kg) + (3.098 * lengte_cm) - (4.330 * leeftijd)

    # --- Activiteitsfactor (PAL) ---
    activiteit_factoren = {
        "weinig":     1.2,
        "licht":      1.375,
        "matig":      1.55,
        "actief":     1.725,
        "zeer_actief": 1.9,
    }
    pal = activiteit_factoren.get(activiteitsniveau, 1.55)
    dagelijkse_calorieen = bmr * pal

    return {
        "bmi": round(bmi, 2),
        "bmi_categorie": bmi_categorie,
        "bmr": round(bmr, 1),
        "dagelijkse_calorieen": round(dagelijkse_calorieen, 1),
    }


# ---------------------------------------------------------------------------
# Stap 5: Snelle testrun (voer uit in PyCharm / VSCode terminal)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    testgevallen = [
        {"gewicht_kg": 75, "lengte_cm": 175, "leeftijd": 30, "geslacht": "man",   "activiteitsniveau": "matig"},
        {"gewicht_kg": 60, "lengte_cm": 165, "leeftijd": 25, "geslacht": "vrouw", "activiteitsniveau": "licht"},
        {"gewicht_kg": 95, "lengte_cm": 180, "leeftijd": 45, "geslacht": "man",   "activiteitsniveau": "actief"},
    ]

    for tc in testgevallen:
        resultaat = bereken_bmi_bmr(**tc)
        print(f"\nInput  : {tc}")
        print(f"Output : {resultaat}")
