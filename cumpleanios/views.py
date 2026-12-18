from datetime import datetime

from django.shortcuts import render
from django.utils import timezone


def calcular_cumpleanios(request):
    plantilla = "cumpleanios/index.html"
    if request.method != "POST":
        return render(request, plantilla, {})

    nombre = request.POST.get("nombre", "").strip()
    fecha = request.POST.get("fecha_nacimiento", "")
    contexto = {"nombre": nombre, "fecha_nacimiento": fecha}
    hoy = timezone.localdate()

    if not nombre or not fecha:
        contexto["error"] = "Ingresa tu nombre y tu fecha de nacimiento."
        return render(request, plantilla, contexto)

    try:
        nacimiento = datetime.strptime(fecha, "%Y-%m-%d").date()
    except ValueError:
        contexto["error"] = "Ingresa una fecha de nacimiento válida."
        return render(request, plantilla, contexto)

    if nacimiento > hoy:
        contexto["error"] = "La fecha de nacimiento no puede ser mayor a la fecha actual."
        return render(request, plantilla, contexto)

    dia_actual = (hoy.month, hoy.day)
    aniversario = (nacimiento.month, nacimiento.day)
    edad = hoy.year - nacimiento.year
    if dia_actual < aniversario:
        edad -= 1

    es_cumpleanios = dia_actual == aniversario
    contexto.update({
        "procesado": True,
        "edad": edad,
        "es_cumpleanios": es_cumpleanios,
        "cuenta_regresiva": list(range(edad, -1, -1)) if es_cumpleanios else [],
    })
    return render(request, plantilla, contexto)
