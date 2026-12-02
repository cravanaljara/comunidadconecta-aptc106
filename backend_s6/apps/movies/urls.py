from django.urls import path
from . import views
app_name='reportes'
urlpatterns=[
 path('',views.reporte_lista,name='lista'),
 path('reportes/nuevo/',views.reporte_crear,name='crear'),
 path('reportes/<int:pk>/',views.reporte_detalle,name='detalle'),
 path('reportes/<int:pk>/editar/',views.reporte_editar,name='editar'),
 path('reportes/<int:pk>/estado/',views.reporte_estado,name='estado'),
 path('reportes/<int:pk>/eliminar/',views.reporte_eliminar,name='eliminar'),
]
