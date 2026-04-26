from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Etudiant


@receiver(post_save, sender=User)
def create_etudiant_profile(sender, instance, created, **kwargs):
    """Crée automatiquement un profil Etudiant quand un utilisateur est ajouté au groupe Étudiant"""
    if created and instance.groups.filter(name='Étudiant').exists():
        Etudiant.objects.create(
            user=instance,
            nom=instance.last_name or instance.username,
            prenom=instance.first_name or instance.username,
            groupe='Groupe A'  # Valeur par défaut
        )


@receiver(post_save, sender=User)
def save_etudiant_profile(sender, instance, **kwargs):
    """Sauvegarde le profil Etudiant quand l'utilisateur est sauvegardé"""
    if hasattr(instance, 'etudiant'):
        instance.etudiant.save()
