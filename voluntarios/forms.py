from django.forms import ModelForm
from .models import Voluntario, Evento

class VoluntarioForm(ModelForm):
    class Meta:
        model = Voluntario
        fields = '__all__'

class EventoForm(ModelForm):
    class Meta:
        model = Evento
        fields = '__all__'