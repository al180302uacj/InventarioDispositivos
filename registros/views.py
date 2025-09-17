from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
import openpyxl
from django.http import HttpResponse
import cloudinary.uploader

from django.urls import reverse
import cloudinary.uploader
import re

# Create your views here.

def home(request):
    dispositivos = dispositivo.objects.all()

    return render(request, 'index.html', {
        'dispositivos': dispositivos,
    })


def agregar_dispositivo(request):
    if request.method == 'POST':
        form = DispositivoForm(request.POST, request.FILES)
        if form.is_valid():
            dispositivo_obj = form.save(commit=False)

            # Subida a Cloudinary si se subió imagen
            imagen = request.FILES.get('imagen')
            if imagen:
                resultado = cloudinary.uploader.upload(imagen, folder="dispositivos")
                url_imagen = resultado.get("secure_url")
                dispositivo_obj.foto_url = url_imagen

            dispositivo_obj.save()
            return redirect('home')
    else:
        form = DispositivoForm()
    
    return render(request, 'agregar.html', {'form': form})


def editar_dispositivo(request, id):
    dispositivo_obj = get_object_or_404(dispositivo, pk=id)

    if request.method == 'POST':
        form = DispositivoForm(request.POST, request.FILES, instance=dispositivo_obj)
        if form.is_valid():
            dispositivo_obj = form.save(commit=False)

            imagen = request.FILES.get('imagen')
            if imagen:
                resultado = cloudinary.uploader.upload(imagen, folder="dispositivos")
                url_imagen = resultado.get("secure_url")
                dispositivo_obj.foto_url = url_imagen

            dispositivo_obj.save()
            return redirect('home')
    else:
        form = DispositivoForm(instance=dispositivo_obj)

    return render(request, 'editar.html', {
        'form': form,
        'dispositivo': dispositivo_obj
    })


def descargar_excel(request):
    # Crear el workbook y la hoja
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Inventario"

    # Encabezados
    encabezados = [
        'Marca', 'Modelo', 'Service Tag', 'Otro', 'Ubicación', 'Departamento',
        'S.O', 'W. Version', 'Tipo Dispositivo', 'Condición', 'Adquisición',
        'Bel Control Tag', 'Foto URL'
    ]
    ws.append(encabezados)

    # Datos
    dispositivos = dispositivo.objects.all()
    for d in dispositivos:
        ws.append([
            d.marca,
            d.modelo,
            d.service_tag or '',
            d.otro or '',
            d.ubicacion,
            d.departamento,
            d.sistema_operativo,
            d.version_windows,
            d.tipo_dispositivo,
            d.condicion,
            d.adquisicion,
            d.bel_control_tag or '',
            d.foto_url or ''
        ])

    # Respuesta HTTP
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Inventario.xlsx'

    wb.save(response)
    return response


def eliminar_dispositivo(request, id):
    dispositivo_obj = get_object_or_404(dispositivo, pk=id)

    # Eliminar imagen de Cloudinary si existe
    if dispositivo_obj.foto_url:
        try:
            # Extraer el public_id desde la URL
            match = re.search(r'/upload/(?:v\d+/)?([^\.]+)', dispositivo_obj.foto_url)
            if match:
                public_id = match.group(1)
                cloudinary.uploader.destroy(public_id)
        except Exception as e:
            print("Error eliminando imagen de Cloudinary:", e)

    # Eliminar el objeto de la base de datos
    dispositivo_obj.delete()
    return redirect('home')