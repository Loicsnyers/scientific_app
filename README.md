# My Scientific Club – BMI & BMR Calculator
### Django Opdracht – Volledig Stappenplan

---

## 1 · Formule (wetenschappelijke context)

**Body Mass Index (BMI) + Basaal Metabolisme Rate (BMR)**

| | Formule |
|---|---|
| **BMI** | `gewicht (kg) ÷ lengte² (m)` |
| **BMR ♂** | `88.362 + 13.397×kg + 4.799×cm − 5.677×leeftijd` |
| **BMR ♀** | `447.593 + 9.247×kg + 3.098×cm − 4.330×leeftijd` |
| **TDEE** | `BMR × activiteitsfactor (PAL)` |

---

## 2 · Inputs (minstens 2)

| Variable | Type | Eenheid |
|---|---|---|
| `gewicht_kg` | float | kilogram |
| `lengte_cm` | float | centimeter |
| `leeftijd` | int | jaren |
| `geslacht` | str | man / vrouw |
| `activiteitsniveau` | str | weinig / licht / matig / actief / zeer_actief |

---

## 3 · Outputs (minstens 2)

| Resultaat | Beschrijving |
|---|---|
| **BMI** | numerieke waarde (kg/m²) |
| **BMI-categorie** | Ondergewicht / Normaal / Overgewicht / Obesitas |
| **BMR** | calorieën/dag in rust |
| **TDEE** | dagelijkse caloriebehoefte |

---

## 4 · Python Script

Zie `bmi_bmr_formula.py` in de root van het project.

---

## 5 · Formule testen (PyCharm / VSCode)

```bash
python bmi_bmr_formula.py
```

Verwachte output:
```
Input  : {'gewicht_kg': 75, 'lengte_cm': 175, 'leeftijd': 30, ...}
Output : {'bmi': 24.49, 'bmi_categorie': 'Normaal gewicht', 'bmr': 1762.7, 'dagelijkse_calorieen': 2732.1}
```

---

## 6 · Directory Structuur

```
my_scientific_club/                 ← root (git-repo)
│
├── bmi_bmr_formula.py              ← stap 4: standalone test-script
├── manage.py                       ← Django CLI
├── db.sqlite3                      ← SQLite database (fase 1)
│
├── my_scientific_club/             ← project-configuratie (stap 13)
│   ├── __init__.py
│   ├── settings.py                 ← DEBUG, ALLOWED_HOSTS, INSTALLED_APPS, DB
│   ├── urls.py                     ← root URL-routing
│   └── wsgi.py
│
└── scientific_app/                 ← Django app (stap 17)
    ├── __init__.py
    ├── admin.py                    ← admin-registratie
    ├── apps.py
    ├── forms.py                    ← BmiBmrForm (validatie)
    ├── models.py                   ← BmiBerekening (M in MVT)
    ├── urls.py                     ← app-URL-routing
    ├── views.py                    ← logica + formule (V in MVT)
    ├── migrations/
    │   └── __init__.py
    └── templates/
        └── scientific_app/         ← T in MVT
            ├── base.html
            ├── index.html          ← invoerformulier
            ├── resultaat.html      ← outputs
            └── geschiedenis.html   ← DB-overzicht
```

---

## 7 · MVT Logica (views.py)

`views.py` bevat:
- **`bereken_bmi_bmr()`** – de formule (Python-functie)
- **`index()`** – GET: toon form / POST: valideer → bereken → opslaan → redirect
- **`resultaat()`** – haal DB-record op, stuur naar template
- **`geschiedenis()`** – alle records uit de SQLite DB

---

## 8 · Template (UI)

`index.html` → 2-koloms grid formulier met 5 invoervelden  
`resultaat.html` → 4 output-kaarten + BMI-referentieschaal  
`geschiedenis.html` → tabel met alle opgeslagen berekeningen  

---

## 9–18 · Setup Commando's

### Stap 9 – IDE
Open de map `my_scientific_club/` in PyCharm of VSCode.

### Stap 10 – Virtuele omgeving aanmaken
```bash
python -m venv myworld
```

### Stap 11 – Virtuele omgeving activeren
```bash
# Windows
myworld\Scripts\activate

# macOS / Linux
source myworld/bin/activate
```

### Stap 12 – Django installeren
```bash
pip install django
```

Controleer:
```bash
python -m django --version
```

### Stap 13 – Nieuw project starten
> ⚠️ Als u de meegeleverde code gebruikt, sla deze stap over – het project bestaat al.

```bash
django-admin startproject my_scientific_club .
```

### Stap 14 – Django project runnen
```bash
python manage.py migrate
python manage.py runserver
```

### Stap 15 – Browser openen
```
http://127.0.0.1:8000
```

### Stap 16 – Verwacht resultaat
> "The install worked successfully! Congratulations!"
> (standaard Django-welkomstpagina vóór eigen URL's)

### Stap 17 – App aanmaken
> ⚠️ Bestaat al in deze repo. Enkel nodig bij een nieuw project:

```bash
python manage.py startapp scientific_app
```

### Stap 18 – Alle bestanden vervolledigen & migraties uitvoeren

Zorg dat `scientific_app` in `settings.py` staat (al gedaan):
```python
INSTALLED_APPS = [
    ...
    'scientific_app',
]
```

Maak de database-tabellen aan:
```bash
python manage.py makemigrations scientific_app
python manage.py migrate
```

Optioneel – admin-account aanmaken:
```bash
python manage.py createsuperuser
```

Start de server:
```bash
python manage.py runserver
```

Open:
- `http://127.0.0.1:8000/` → Calculator
- `http://127.0.0.1:8000/geschiedenis/` → Geschiedenis
- `http://127.0.0.1:8000/admin/` → Django Admin

---

## Fase 2 – Cloud SQL (AWS / GCP)

In `settings.py`, vervang het `DATABASES`-blok door:

```python
# GCP Cloud SQL (PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME':     'scientific_db',
        'USER':     'db_user',
        'PASSWORD': 'db_password',
        'HOST':     '/cloudsql/project:region:instance',
        'PORT':     '5432',
    }
}
```

Installeer de adapter: `pip install psycopg2-binary`  
Voer daarna `python manage.py migrate` opnieuw uit.

---

## URLs Overzicht

| URL | View | Naam |
|---|---|---|
| `/` | `index` | `index` |
| `/resultaat/<pk>/` | `resultaat` | `resultaat` |
| `/geschiedenis/` | `geschiedenis` | `geschiedenis` |
| `/admin/` | Django Admin | – |
