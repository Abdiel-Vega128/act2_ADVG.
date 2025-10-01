from django.shortcuts import render, HttpResponse

# Create your views here.
def inicio(request):
    return HttpResponse('<h1>Hola Abdiel Daniel Vega Sanchez del Gpo 5J</h1>')
