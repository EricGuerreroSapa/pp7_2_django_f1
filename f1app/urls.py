from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_escuderias, name='lista'),
    path('escuderia/<int:pk>/', views.detalle_escuderia, name='detalle'),
    path('crear/', views.crear_escuderia, name='crear'),
    path('editar/<int:pk>/', views.editar_escuderia, name='editar'),
    path('eliminar/<int:pk>/', views.eliminar_escuderia, name='eliminar'),
]
