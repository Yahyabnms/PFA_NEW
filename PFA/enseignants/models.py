from django.db import models
from django.contrib.auth.models import User

class Enseignant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50)
    email = models.EmailField()

    def __str__(self):
        return f"{self.prenom} {self.nom}"


