from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Encadrant
from .forms import EncadrantForm

# List all encadrants
class EncadrantListView(ListView):
    model = Encadrant
    template_name = "encadrants/list_encadrants.html"
    context_object_name = "encadrants"

# Detail view
class EncadrantDetailView(DetailView):
    model = Encadrant
    template_name = "encadrants/detail_encadrant.html"
    context_object_name = "encadrant"

# Create
class EncadrantCreateView(CreateView):
    model = Encadrant
    form_class = EncadrantForm
    template_name = "encadrants/add_encadrant.html"
    success_url = reverse_lazy("encadrants:list")

# Update
class EncadrantUpdateView(UpdateView):
    model = Encadrant
    form_class = EncadrantForm
    template_name = "encadrants/edit_encadrant.html"
    success_url = reverse_lazy("encadrants:list")

# Delete
class EncadrantDeleteView(DeleteView):
    model = Encadrant
    template_name = "encadrants/delete_encadrant.html"
    success_url = reverse_lazy("encadrants:list")
