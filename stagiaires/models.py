from django.db import models
from encadrants.models import Encadrant

class Stagiaire(models.Model):
    STATUT_CHOICES = (
        ('en cours', 'En cours'),
        ('termine', 'Terminé'),
    )

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    specialite = models.CharField(max_length=100)
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en cours')
    encadrant = models.ForeignKey(Encadrant, on_delete=models.SET_NULL, null=True, related_name="stagiaires")

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.specialite}"
