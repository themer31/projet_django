from django import forms
from .models import Encadrant

class EncadrantForm(forms.ModelForm):
    class Meta:
        model = Encadrant
        fields = ['nom', 'email', 'telephone', 'specialite']
