from django.contrib import admin
from django.urls import path
from web.views import home # Importamos la función que hiciste en views.py

urlpatterns = [
    path('admin/', admin.site.urls), # Acceso al panel de administración
    path('', home, name='home'),     # Página de inicio: TATTOO ARTE
]