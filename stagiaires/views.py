from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Stagiaire
from .forms import StagiaireForm

# List all stagiaires
class StagiaireListView(ListView):
    model = Stagiaire
    template_name = "stagiaires/list_stagiaires.html"
    context_object_name = "stagiaires"

# Detail view
class StagiaireDetailView(DetailView):
    model = Stagiaire
    template_name = "stagiaires/detail_stagiaire.html"
    context_object_name = "stagiaire"

# Create
class StagiaireCreateView(CreateView):
    model = Stagiaire
    form_class = StagiaireForm
    template_name = "stagiaires/add_stagiaire.html"
    success_url = reverse_lazy("stagiaires:list")

# Update
class StagiaireUpdateView(UpdateView):
    model = Stagiaire
    form_class = StagiaireForm
    template_name = "stagiaires/edit_stagiaire.html"
    success_url = reverse_lazy("stagiaires:list")

# Delete
class StagiaireDeleteView(DeleteView):
    model = Stagiaire
    template_name = "stagiaires/delete_stagiaire.html"
    success_url = reverse_lazy("stagiaires:list")
