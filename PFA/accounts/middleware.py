from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse


class AdminAccessMiddleware:
    """
    Middleware pour restreindre l'accès à l'admin Django selon les rôles
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Vérifier si l'utilisateur tente d'accéder à l'admin
        if request.path.startswith('/admin/'):
            if request.user.is_authenticated:
                # Restrictions spécifiques pour la gestion des utilisateurs
                if request.path.startswith('/admin/auth/user/'):
                    if not (request.user.is_superuser or request.user.groups.filter(name='Admin').exists()):
                        messages.error(request, 'Accès à la gestion des utilisateurs refusé. Réservé aux administrateurs uniquement.')
                        return redirect('accounts:home')
                
                # Restrictions spécifiques pour la gestion des groupes
                elif request.path.startswith('/admin/auth/group/'):
                    if not (request.user.is_superuser or request.user.groups.filter(name='Admin').exists()):
                        messages.error(request, 'Accès à la gestion des groupes refusé. Réservé aux administrateurs uniquement.')
                        return redirect('accounts:home')
                
                # Accès général à l'admin
                else:
                    if not (request.user.is_superuser or 
                            request.user.is_staff or 
                            request.user.groups.filter(name='Admin').exists()):
                        messages.error(request, 'Accès à l\'administration refusé. Réservé aux administrateurs.')
                        return redirect('accounts:home')
        return self.get_response(request)


class RoleBasedAccessMiddleware:
    """
    Middleware pour vérifier les accès selon les rôles sur toutes les pages
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Ne pas appliquer les restrictions sur les pages de login et home
        if request.path in ['/login/', '/accounts/login/', '/', '/accounts/']:
            return self.get_response(request)

        # Si l'utilisateur est authentifié, vérifier les accès
        if request.user.is_authenticated:
            user_role = self.get_user_role(request.user)
            
            # Restrictions spécifiques selon les URLs
            if user_role == 'Enseignant':
                # Les enseignants ne peuvent pas accéder aux pages étudiants
                if request.path.startswith('/etudiants/'):
                    messages.error(request, 'Accès refusé. Les enseignants ne peuvent pas accéder aux pages étudiants.')
                    return redirect('accounts:home')
                
                # Les enseignants ne peuvent pas accéder à certaines pages admin
                if request.path.startswith('/admin/auth/user/') or request.path.startswith('/admin/auth/group/'):
                    messages.error(request, 'Accès refusé. Réservé aux administrateurs.')
                    return redirect('accounts:home')

            elif user_role == 'Étudiant':
                # Les étudiants ne peuvent pas accéder aux pages enseignants
                if request.path.startswith('/enseignants/'):
                    messages.error(request, 'Accès refusé. Les étudiants ne peuvent pas accéder aux pages enseignants.')
                    return redirect('accounts:home')
                
                # Les étudiants ne peuvent pas accéder à l'admin sauf pour voir
                if request.path.startswith('/admin/') and not request.path.startswith('/admin/'):
                    messages.error(request, 'Accès à l\'administration refusé. Réservé aux administrateurs.')
                    return redirect('accounts:home')

        return self.get_response(request)

    def get_user_role(self, user):
        """Déterminer le rôle principal de l'utilisateur"""
        if user.is_superuser:
            return 'Admin'
        
        group_names = [group.name for group in user.groups.all()]
        
        if 'Admin' in group_names:
            return 'Admin'
        elif 'Enseignant' in group_names:
            return 'Enseignant'
        elif 'Étudiant' in group_names:
            return 'Étudiant'
        else:
            return 'Inconnu'
