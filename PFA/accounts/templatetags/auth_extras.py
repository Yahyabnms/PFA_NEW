from django import template

register = template.Library()


@register.filter(name='is_admin')
def is_admin(user):
    """Vérifie si l'utilisateur est admin ou superuser"""
    if not user.is_authenticated:
        return False
    return user.is_superuser or user.groups.filter(name='Admin').exists()


@register.filter(name='is_enseignant')
def is_enseignant(user):
    """Vérifie si l'utilisateur est enseignant"""
    if not user.is_authenticated:
        return False
    return user.groups.filter(name='Enseignant').exists()


@register.filter(name='is_etudiant')
def is_etudiant(user):
    """Vérifie si l'utilisateur est étudiant"""
    if not user.is_authenticated:
        return False
    return user.groups.filter(name='Étudiant').exists()
