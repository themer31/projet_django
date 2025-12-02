from django.db import models

class Encadrant(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    specialite = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.nom} - {self.specialite}"
