from django.urls import path
from .views import *

urlpatterns = [
    path('', VoluntarioListView.as_view(), name='home'),
    path('crear_voluntario/', VoluntarioCreateView.as_view(), name='crear_voluntario'),
    path('editar_voluntario/<int:pk>/', VoluntarioUpdateView.as_view(), name='editar_voluntario'),
    path('eliminar_voluntario/<int:pk>/', VoluntarioDeleteView.as_view(), name='eliminar_voluntario'),
    path('lista_eventos', EventoListView.as_view(), name='lista_eventos'),
    path('crear_evento/', EventoCreateView.as_view(), name='crear_evento'),
    path('editar_evento/<int:pk>/', EventoUpdateView.as_view(), name='editar_evento'),
    path('eliminar_evento/<int:pk>/', EventoDeleteView.as_view(), name='eliminar_evento'),
]