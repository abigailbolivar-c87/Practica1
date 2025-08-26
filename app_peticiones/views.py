from django.shortcuts import render

from django.http import HttpResponse

def inicio(request):
    return HttpResponse("Hola Abigail..  curso de Django")

def acerca_de_mi(request):
    datos = {
        'Nombre': 'Abigail',
        'Edad': 41,
        'Trabajo': 'CETis 87'
    }
    info = f"<h1>Acerca de mí</h1><p>Nombre: {datos['Nombre']}</p><p>Edad: {datos['Edad']}</p><p>Trabajo: {datos['Trabajo']}</p>"
    return HttpResponse(info)


def hola(request, aida):
    return HttpResponse(f"<h1>¡Hola, {aida}!</h1>")


def calcula_suma(request, num1, num2):
    resultado = num1 + num2
    return HttpResponse(f"<h1>La suma de {num1} + {num2} es {resultado}</h1>")