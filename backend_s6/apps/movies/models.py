from django.db import models
from django.urls import reverse

class Reporte(models.Model):
    CATEGORIAS = [
      ('alumbrado', 'Alumbrado público'), ('basura', 'Basura y limpieza'),
      ('vialidad', 'Calles y veredas'), ('otros', 'Otros'),
    ]
    ESTADOS = [('pendiente','Pendiente'), ('revision','En revisión'), ('resuelto','Resuelto')]
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(max_length=500)
    ubicacion = models.CharField(max_length=180)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-creado']
        verbose_name = 'Reporte de incidencia'
        verbose_name_plural = 'Reportes de incidencias'

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse('reportes:detalle', kwargs={'pk':self.pk})
