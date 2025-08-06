from django.http import HttpResponse, JsonResponse

def saludar(request):
    return HttpResponse("<h1>Hola mundo desde mi primera vista Django<h1/>")

def Bienvenida(request):
    return HttpResponse("<h1>Bienvenidos a mi página web<h1/>")

def sumar(request):
    a = int (request.GET.get("a"))
    b = int (request.GET.get("b"))
    resultado = a + b
    return JsonResponse({
        "resultado":resultado
    })