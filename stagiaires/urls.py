from django.urls import path
from . import views

app_name = "stagiaires"

urlpatterns = [
    path("", views.StagiaireListView.as_view(), name="list"),
    path("add/", views.StagiaireCreateView.as_view(), name="add"),
    path("<int:pk>/", views.StagiaireDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", views.StagiaireUpdateView.as_view(), name="edit"),
    path("<int:pk>/delete/", views.StagiaireDeleteView.as_view(), name="delete"),
]
