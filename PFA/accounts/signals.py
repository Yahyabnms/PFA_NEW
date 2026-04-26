from django.db.models.signals import post_save, pre_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.contrib.auth.models import Group
from django.db.models import Q


@receiver(pre_save, sender=User)
def ensure_admin_is_staff(sender, instance, **kwargs):
    """
    Signal pour garantir que tous les administrateurs sont automatiquement des membres du staff
    """
    if instance.pk:  # Si l'utilisateur existe déjà (mise à jour)
        try:
            user = User.objects.get(pk=instance.pk)
            # Vérifier si l'utilisateur est dans le groupe Admin
            is_admin = (user.is_superuser or 
                        user.groups.filter(name='Admin').exists() or
                        instance.is_superuser or
                        (hasattr(instance, '_state') and instance._state.db == 'default'))
            
            # Si c'est un admin, s'assurer qu'il est staff
            if is_admin:
                instance.is_staff = True
        except User.DoesNotExist:
            pass
    else:  # Nouvel utilisateur
        # Pour les nouveaux utilisateurs, on vérifiera après la création
        pass


@receiver(post_save, sender=User)
def update_staff_status_on_group_change(sender, instance, created, **kwargs):
    """
    Signal pour mettre à jour le statut staff lorsqu'un utilisateur est ajouté/retiré du groupe Admin
    """
    if not created:  # Seulement pour les mises à jour
        # Vérifier si l'utilisateur est dans le groupe Admin ou est superuser
        is_admin = (instance.is_superuser or 
                   instance.groups.filter(name='Admin').exists())
        
        # Mettre à jour le statut staff si nécessaire
        if is_admin and not instance.is_staff:
            instance.is_staff = True
            instance.save(update_fields=['is_staff'])
        elif not is_admin and instance.is_staff and not instance.is_superuser:
            # Si l'utilisateur n'est plus admin mais reste staff, on peut choisir de le garder staff
            # Pour l'instant, on ne fait rien pour éviter de casser les permissions existantes
            pass


@receiver(post_save, sender=User)
def ensure_admin_staff_on_creation(sender, instance, created, **kwargs):
    """
    Signal pour garantir que les nouveaux utilisateurs admin sont automatiquement staff
    """
    if created:
        # Vérifier si le nouvel utilisateur est admin
        is_admin = (instance.is_superuser or 
                   instance.groups.filter(name='Admin').exists())
        
        if is_admin and not instance.is_staff:
            instance.is_staff = True
            instance.save(update_fields=['is_staff'])
