"""
scientific_app/urls.py
Stap 18: URL-configuratie voor de app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('',                    views.index,      name='index'),
    path('resultaat/<int:pk>/', views.resultaat,  name='resultaat'),
    path('geschiedenis/',       views.geschiedenis, name='geschiedenis'),
]
