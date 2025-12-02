from django.urls import path
from . import views

app_name = "encadrants"

urlpatterns = [
    path("", views.EncadrantListView.as_view(), name="list"),
    path("add/", views.EncadrantCreateView.as_view(), name="add"),
    path("<int:pk>/", views.EncadrantDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", views.EncadrantUpdateView.as_view(), name="edit"),
    path("<int:pk>/delete/", views.EncadrantDeleteView.as_view(), name="delete"),
]
