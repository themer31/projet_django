from django import forms
from .models import Stagiaire

class StagiaireForm(forms.ModelForm):
    class Meta:
        model = Stagiaire
        fields = ['nom', 'prenom', 'email', 'telephone', 'specialite', 'date_debut', 'date_fin', 'statut', 'encadrant']
