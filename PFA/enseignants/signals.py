from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Enseignant


@receiver(post_save, sender=User)
def create_enseignant_profile(sender, instance, created, **kwargs):
    """Crée automatiquement un profil Enseignant quand un utilisateur est ajouté au groupe Enseignant"""
    if created and instance.groups.filter(name='Enseignant').exists():
        Enseignant.objects.create(
            user=instance,
            nom=instance.last_name or instance.username,
            prenom=instance.first_name or instance.username,
            email=instance.email or ''
        )


@receiver(post_save, sender=User)
def save_enseignant_profile(sender, instance, **kwargs):
    """Sauvegarde le profil Enseignant quand l'utilisateur est sauvegardé"""
    if hasattr(instance, 'enseignant'):
        instance.enseignant.save()
