from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps

def admin_required(view_func):
    """
    Décorateur pour restreindre l'accès aux administrateurs uniquement
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('accounts:login')
        
        if not (request.user.is_superuser or request.user.groups.filter(name='Admin').exists()):
            messages.error(request, 'Accès refusé. Cette page est réservée aux administrateurs.')
            return redirect('accounts:home')
        
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def enseignant_required(view_func):
    """
    Décorateur pour restreindre l'accès aux enseignants et administrateurs
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('accounts:login')
        
        if not (request.user.is_superuser or 
                request.user.groups.filter(name='Admin').exists() or 
                request.user.groups.filter(name='Enseignant').exists()):
            messages.error(request, 'Accès refusé. Cette page est réservée aux enseignants.')
            return redirect('accounts:home')
        
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def etudiant_required(view_func):
    """
    Décorateur pour restreindre l'accès aux étudiants et administrateurs
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('accounts:login')
        
        if not (request.user.is_superuser or 
                request.user.groups.filter(name='Admin').exists() or 
                request.user.groups.filter(name='Étudiant').exists()):
            messages.error(request, 'Accès refusé. Cette page est réservée aux étudiants.')
            return redirect('accounts:home')
        
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def role_required(allowed_roles):
    """
    Décorateur générique pour restreindre l'accès à des rôles spécifiques
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
                return redirect('accounts:login')
            
            user_roles = []
            if request.user.is_superuser:
                user_roles.append('Admin')
            else:
                user_roles.extend([group.name for group in request.user.groups.all()])
            
            # Vérifier si l'utilisateur a au moins un des rôles autorisés
            if not any(role in user_roles for role in allowed_roles):
                allowed_roles_str = ', '.join(allowed_roles)
                messages.error(request, f'Accès refusé. Rôles autorisés: {allowed_roles_str}')
                return redirect('accounts:home')
            
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator
