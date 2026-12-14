from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from musica.models import Vinilos, Clientes, Ventas

import datetime
from musica.forms import FormVinilos

from django.http import JsonResponse
from rest_framework import viewsets
from musica.serializers import VinilosSerializer

@login_required
def inicio(request):
    return render(request, 'inicio.html')

@login_required
def index(request):
    vinilos = Vinilos.objects.all()
    data = {'vinilos': vinilos}
    return render(request, 'index.html', data)

@login_required
def comprar(request, id):
    DESCUENTO = 37
    form = FormVinilos()
    form.fields['id_vinilo'].initial = id
    if request.method == 'POST':
        form = FormVinilos(request.POST)
        if form.is_valid():
            vinilo = Vinilos.objects.get(id=id)

            cantidad = form.cleaned_data['cantidad']
            vinilo.stock -= cantidad
            vinilo.save()

            venta = Ventas()
            venta.vinilo = vinilo
            venta.cliente = Clientes.objects.first()   # TEMPORAL
            venta.cantidad = cantidad
            venta.codigo = form.cleaned_data['codigo']
            venta.fecha = datetime.date.today()

            descuento = DESCUENTO if venta.codigo != "" else 0
            total_original = cantidad * vinilo.precio
            total_descuento = total_original * descuento // 100
            total_final = total_original - total_descuento

            venta.total_original = total_original
            venta.total_descuento = total_descuento
            venta.total_final = total_final
            venta.save()

            return redirect('/ticket/' + str(venta.id))

    vinilo = Vinilos.objects.get(id=id)
    data = {'vinilo': vinilo, 'form': form}
    return render(request, 'comprar.html', data)

@login_required
def ticket(request, id):
    venta = Ventas.objects.get(id=id)
    data = {'venta': venta}
    return render(request, 'ticket.html', data)


class VinilosViewSet(viewsets.ModelViewSet):
    queryset = Vinilos.objects.all()
    serializer_class = VinilosSerializer