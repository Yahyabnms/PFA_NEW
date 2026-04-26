from django.db import models
from django.core.exceptions import ValidationError
from salles.models import Salle
from enseignants.models import Enseignant
from matieres.models import Matiere

class Seance(models.Model):
    salle = models.ForeignKey(Salle, on_delete=models.CASCADE)
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE)
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)

    date = models.DateField()
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()

    def clean(self):
        # Vérifier les conflits pour la salle
        conflits_salle = Seance.objects.filter(
            salle=self.salle,
            date=self.date,
        ).exclude(pk=self.pk).filter(
            models.Q(heure_debut__lt=self.heure_fin, heure_fin__gt=self.heure_debut)
        )
        if conflits_salle.exists():
            raise ValidationError("Désolé, cette salle est déjà occupée à cette heure.")

        # Vérifier les conflits pour l'enseignant
        conflits_enseignant = Seance.objects.filter(
            enseignant=self.enseignant,
            date=self.date,
        ).exclude(pk=self.pk).filter(
            models.Q(heure_debut__lt=self.heure_fin, heure_fin__gt=self.heure_debut)
        )
        if conflits_enseignant.exists():
            raise ValidationError("Désolé, cet enseignant est déjà occupé à cette heure.")

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.matiere} - {self.salle}"
