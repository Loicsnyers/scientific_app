"""
my_scientific_club/urls.py
Stap 18: Root URL configuratie – koppelt project aan scientific_app urls
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('scientific_app.urls')),   # ← stuurt '/' door naar de app
]
