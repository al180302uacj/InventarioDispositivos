from django.urls import path
from . import views

from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', views.home, name = 'home'),
    path('agregar/', views.agregar_dispositivo, name='agregar_dispositivo'),
    path('editar/<int:id>/', views.editar_dispositivo, name='editar_dispositivo'),
    path('eliminar/<int:id>/', views.eliminar_dispositivo, name='eliminar_dispositivo'),
    path('descargar/', views.descargar_excel, name='descargar_excel'),
]