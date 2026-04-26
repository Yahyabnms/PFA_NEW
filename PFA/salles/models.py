from django.db import models

class Salle(models.Model):
    nom = models.CharField(max_length=50)
    type_salle = models.CharField(max_length=20)  # TP ou TD
    capacite = models.IntegerField()

    def __str__(self):
        return self.nom
