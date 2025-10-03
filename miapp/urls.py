from django.urls import path
from .views import HomeView, RecetaListView, RecetaDetailView, contacto, contacto_ok

urlpatterns = [
    path('', HomeView.as_view(), name='home'),  # ← usa la clase
    path('recetas/', RecetaListView.as_view(), name='recetas'),
    path('recetas/<int:pk>/', RecetaDetailView.as_view(), name='receta_detalle'),
    path('contacto/', contacto, name='contacto'),
    path('contacto/ok/', contacto_ok, name='contacto_ok'),
]