from django.db import migrations, models

class Migration(migrations.Migration):
    initial=True
    dependencies=[]
    operations=[
      migrations.CreateModel(
       name='Reporte',
       fields=[
        ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
        ('titulo',models.CharField(max_length=100)),
        ('descripcion',models.TextField(max_length=500)),
        ('ubicacion',models.CharField(max_length=180)),
        ('categoria',models.CharField(choices=[('alumbrado','Alumbrado público'),('basura','Basura y limpieza'),('vialidad','Calles y veredas'),('otros','Otros')], max_length=20)),
        ('estado',models.CharField(choices=[('pendiente','Pendiente'),('revision','En revisión'),('resuelto','Resuelto')],default='pendiente',max_length=20)),
        ('creado',models.DateTimeField(auto_now_add=True)),
        ('actualizado',models.DateTimeField(auto_now=True)),
       ],options={'ordering':['-creado'],'verbose_name':'Reporte de incidencia','verbose_name_plural':'Reportes de incidencias'}),
    ]
