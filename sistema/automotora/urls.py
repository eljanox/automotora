from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name ='inicio'),
    path('nosotros', views.nosotros, name = 'nosotros'),
    # Rutas ACTUALIZADAS
    path('inventario', views.inventario, name='inventario'), 
    path('inventario/crear', views.crear_vehiculo, name='crear_vehiculo'), # Nuevo name
    path('inventario/eliminar/<int:vehiculo_id>/', views.eliminar_vehiculo, name='eliminar_vehiculo') # Nuevo name y parámetro
]