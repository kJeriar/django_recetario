# miapp/views.py
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Receta

class HomeView(ListView):
    template_name = 'home.html'
    model = Receta
    context_object_name = 'recetas'
    queryset = Receta.objects.order_by('-creado')[:6]  
    def get_queryset(self):
        return Receta.objects.order_by('-creado')[:6]

class RecetaListView(ListView):
    template_name = 'recetas/lista.html'
    model = Receta
    context_object_name = 'recetas'
    paginate_by = 8

    def get_queryset(self):
        qs = super().get_queryset().order_by('-creado')
        # Mantén tu filtro vegetariana si lo usas
        if self.request.GET.get('vege') == '1':
            qs = qs.filter(vegetariana=True)
        return qs

    def get_paginate_by(self, queryset):
        # Si viene ?all=1, desactiva la paginación
        if self.request.GET.get('all') == '1':
            return None
        return self.paginate_by


class RecetaDetailView(DetailView):
    template_name = 'recetas/detalle.html'
    model = Receta
    context_object_name = 'receta'

def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        email = request.POST.get('email', '').strip()
        mensaje = request.POST.get('mensaje', '').strip()

        if not (nombre and email and mensaje):
            messages.warning(request, 'Por favor completa todos los campos.')
            return redirect('contacto')

        # Aquí podrías enviar email o guardar en DB.
        messages.success(request, '¡Gracias! Tu mensaje fue enviado.')
        return redirect('contacto_ok')

    return render(request, 'contacto.html')

def contacto_ok(request):
    return render(request, 'contacto_ok.html')
