from django.shortcuts import render, redirect
from .models import Vehiculo
from .forms import VehiculoForm

# Vistas de páginas estáticas
def inicio(request):
    return render(request, "inicio.html") # <-- Busca en la carpeta raíz 'templates'

def nosotros(request):
    return render(request, "nosotros.html") # <-- Busca en la carpeta raíz 'templates'

# Vista del inventario (CRUD - Read)
def inventario(request):
    vehiculos = Vehiculo.objects.all()
    contexto = {'vehiculos': vehiculos}
    # Busca en 'automotora/templates/automotora/index.html'
    return render(request, 'automotora/index.html', contexto)

# Vista para eliminar (CRUD - Delete)
def eliminar_vehiculo(request, vehiculo_id):
    vehiculo = Vehiculo.objects.get(id=vehiculo_id)
    vehiculo.delete()
    return redirect('inventario')

# Vista para crear (CRUD - Create)
def crear_vehiculo(request):
    formulario = VehiculoForm(request.POST or None)
    if formulario.is_valid():
        formulario.save()
        return redirect('inventario')
    contexto = {"formulario": formulario}
    # Busca en 'automotora/templates/automotora/crear.html'
    return render(request, "automotora/crear.html", contexto)