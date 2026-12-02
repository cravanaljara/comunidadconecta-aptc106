from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Reporte

class ReporteCRUDTests(TestCase):
    def setUp(self):
        self.usuario = get_user_model().objects.create_user(username='alumno',password='ClaveSegura123!')
        self.client.force_login(self.usuario)
        self.datos = {'titulo':'Bache frente a la plaza','descripcion':'Bache en calle principal',
                      'ubicacion':'Plaza central','categoria':'vialidad'}

    def test_crear_y_listar(self):
        r=self.client.post(reverse('reportes:crear'),self.datos)
        self.assertEqual(r.status_code,302)
        self.assertEqual(Reporte.objects.count(),1)
        self.assertContains(self.client.get(reverse('reportes:lista')),'Bache frente a la plaza')

    def test_editar(self):
        obj=Reporte.objects.create(**self.datos)
        nuevos={**self.datos,'titulo':'Bache corregido'}
        self.client.post(reverse('reportes:editar',args=[obj.pk]),nuevos)
        obj.refresh_from_db()
        self.assertEqual(obj.titulo,'Bache corregido')

    def test_borrar_requiere_post(self):
        obj=Reporte.objects.create(**self.datos)
        self.client.get(reverse('reportes:eliminar',args=[obj.pk]))
        self.assertTrue(Reporte.objects.filter(pk=obj.pk).exists())
        self.client.post(reverse('reportes:eliminar',args=[obj.pk]))
        self.assertFalse(Reporte.objects.filter(pk=obj.pk).exists())

    def test_validacion_titulo_obligatorio(self):
        r=self.client.post(reverse('reportes:crear'),{**self.datos,'titulo':''})
        self.assertEqual(r.status_code,200)
        self.assertEqual(Reporte.objects.count(),0)

    def test_cambiar_estado(self):
        obj=Reporte.objects.create(**self.datos)
        self.client.post(reverse('reportes:estado',args=[obj.pk]),{'estado':'resuelto'})
        obj.refresh_from_db()
        self.assertEqual(obj.estado,'resuelto')

    def test_anónimo_no_puede_crear(self):
        self.client.logout()
        response=self.client.get(reverse('reportes:crear'))
        self.assertEqual(response.status_code,302)
        self.assertIn('/ingresar/',response.url)
