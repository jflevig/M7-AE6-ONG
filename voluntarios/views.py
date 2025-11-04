from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Voluntario, Evento
from .forms import VoluntarioForm, EventoForm
from django.urls import reverse_lazy

class VoluntarioListView(ListView):
    model = Voluntario
    template_name = 'voluntario_lista.html'
    context_object_name = 'voluntarios'

class VoluntarioCreateView(CreateView):
    model = Voluntario
    form_class = VoluntarioForm
    template_name = 'voluntario_form.html'
    success_url = reverse_lazy('home')

class VoluntarioUpdateView(UpdateView):
    model = Voluntario
    fields = ['nombre', 'email', 'telefono']
    template_name = 'voluntario_form.html'
    success_url = reverse_lazy('home')

class VoluntarioDeleteView(DeleteView):
    model = Voluntario
    template_name = 'voluntario_delete.html'
    success_url = reverse_lazy('home')

class EventoListView(ListView):
    model = Evento
    template_name = 'evento_lista.html'
    context_object_name = 'eventos'

class EventoCreateView(CreateView):
    model = Evento
    form_class = EventoForm
    template_name = 'evento_form.html'
    success_url = reverse_lazy('lista_eventos')

class EventoUpdateView(UpdateView):
    model = Evento
    fields = ['titulo', 'descripcion', 'fecha', 'voluntarios']
    template_name = 'evento_form.html'
    success_url = reverse_lazy('lista_eventos')

class EventoDeleteView(DeleteView):
    model = Evento
    template_name = 'evento_delete.html'
    success_url = reverse_lazy('lista_eventos')































