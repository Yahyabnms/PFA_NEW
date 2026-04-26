from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from functools import wraps

def login_required_message(view_func):
    """
    Décorateur personnalisé qui exige la connexion et affiche un message personnalisé
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        # Si l'utilisateur n'est pas connecté, ajouter le message et rediriger
        if not request.user.is_authenticated:
            messages.info(request, 'Vous devez être connecté pour accéder à cette page.')
            # Utiliser la même redirection que login_required
            from django.contrib.auth.views import redirect_to_login
            path = request.build_absolute_uri()
            return redirect_to_login(path, 'accounts:login')
        
        return view_func(request, *args, **kwargs)
    
    return _wrapped_view


def is_etudiant(user):
    """Vérifie si l'utilisateur est un étudiant"""
    return user.groups.filter(name='Étudiant').exists()


def etudiant_readonly(view_func):
    """
    Décorateur qui redirige les étudiants vers l'emploi du temps
    car ils n'ont pas accès aux pages de gestion
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_authenticated and is_etudiant(request.user):
            messages.warning(request, 'En tant qu\'étudiant, vous ne pouvez consulter que l\'emploi du temps.')
            return redirect('seances:emploi_du_temps')
        return view_func(request, *args, **kwargs)
    return _wrapped_view
