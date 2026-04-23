from django.shortcuts import render

from django.shortcuts import render

# Esta es la función que "llama" a tu página de inicio
def home(request):
    return render(request, 'web/home.html')