from django.contrib import admin

# Register your models here.
from .models import Receta

@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'vegetariana', 'creado')
    list_filter = ('vegetariana',)   
    search_fields = ('nombre',)