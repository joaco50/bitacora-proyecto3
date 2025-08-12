from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request="index.html")
def cena(request):
    return render(request="cena.html")
def almuerzo(request):
    return render(request="almuerzo.html")
def desayuno(request):
    return render(request="desayuno.html")