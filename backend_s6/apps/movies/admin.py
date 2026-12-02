from django.contrib import admin
from .models import Reporte
@admin.register(Reporte)
class ReporteAdmin(admin.ModelAdmin):
    list_display=('titulo','categoria','estado','ubicacion','creado')
    list_filter=('estado','categoria')
    search_fields=('titulo','ubicacion')
