"""Vistas CRUD adaptadas del ejemplo de películas recibido en la Semana 6."""
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseNotAllowed
from django.shortcuts import render, redirect, get_object_or_404
from .models import Reporte
from .forms import ReporteForm, EstadoForm

@login_required
def reporte_lista(request):
    reportes = Reporte.objects.all()
    return render(request, 'movies/index.html', {'reportes':reportes})

@login_required
def reporte_detalle(request, pk):
    reporte = get_object_or_404(Reporte, pk=pk)
    return render(request, 'movies/detail.html', {'reporte':reporte})

@login_required
def reporte_crear(request):
    formulario = ReporteForm(request.POST or None)
    if request.method == 'POST' and formulario.is_valid():
        reporte = formulario.save()
        messages.success(request, 'Reporte creado correctamente.')
        return redirect('reportes:detalle', pk=reporte.pk)
    return render(request, 'movies/form.html', {'form':formulario,'accion':'Crear reporte'})

@login_required
def reporte_editar(request, pk):
    reporte = get_object_or_404(Reporte, pk=pk)
    formulario = ReporteForm(request.POST or None, instance=reporte)
    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        messages.success(request,'Reporte actualizado.')
        return redirect('reportes:detalle', pk=reporte.pk)
    return render(request, 'movies/form.html', {'form':formulario,'accion':'Editar reporte'})

@login_required
def reporte_estado(request, pk):
    reporte = get_object_or_404(Reporte, pk=pk)
    formulario = EstadoForm(request.POST or None, instance=reporte)
    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        messages.success(request,'Estado actualizado.')
        return redirect('reportes:detalle', pk=reporte.pk)
    return render(request, 'movies/form.html', {'form':formulario,'accion':'Cambiar estado'})

@login_required
def reporte_eliminar(request, pk):
    reporte = get_object_or_404(Reporte, pk=pk)
    if request.method == 'POST':
        reporte.delete()
        messages.success(request,'Reporte eliminado.')
        return redirect('reportes:lista')
    if request.method != 'GET':
        return HttpResponseNotAllowed(['GET','POST'])
    return render(request, 'movies/confirm_delete.html', {'reporte':reporte})
