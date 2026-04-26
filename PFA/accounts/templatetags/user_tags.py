from django import template

register = template.Library()

@register.filter
def is_in_group(user, group_name):
    """Vérifie si l'utilisateur appartient à un groupe donné"""
    if not user.is_authenticated:
        return False
    return user.groups.filter(name=group_name).exists()
