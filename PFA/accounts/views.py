from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from seances.models import Seance
from enseignants.models import Enseignant
from etudiants.models import Etudiant
from matieres.models import Matiere
from salles.models import Salle

def home_view(request):
    """Page d'accueil - Login si non authentifié, Dashboard selon le rôle si authentifié"""
    if not request.user.is_authenticated:
        return login_view(request)
    
    # Afficher les groupes de l'utilisateur pour debug
    user_groups = list(request.user.groups.values_list('name', flat=True))
    print(f"DEBUG - User: {request.user.username}, Groups: {user_groups}")
    
    # Déterminer le rôle et rediriger vers le template approprié
    if request.user.is_superuser or request.user.groups.filter(name='Admin').exists():
        return admin_dashboard(request)
    elif request.user.groups.filter(name='Enseignant').exists():
        return enseignant_dashboard(request)
    elif request.user.groups.filter(name='Étudiant').exists():
        return etudiant_dashboard(request)
    elif request.user.groups.filter(name='Etudiant').exists():
        return etudiant_dashboard(request)
    else:
        # Si aucun rôle spécifique, considérer comme étudiant par défaut
        messages.info(request, f"Groupe détecté: {', '.join(user_groups) if user_groups else 'Aucun'}")
        return etudiant_dashboard(request)

def admin_dashboard(request):
    """Dashboard pour les administrateurs"""
    context = {
        'total_seances': Seance.objects.count(),
        'total_enseignants': Enseignant.objects.count(),
        'total_etudiants': Etudiant.objects.count(),
        'total_matieres': Matiere.objects.count(),
        'total_salles': Salle.objects.count(),
        'seances_recentes': Seance.objects.all().order_by('-date')[:5],
        'user_role': 'admin',
    }
    return render(request, 'accounts/home_admin.html', context)

def enseignant_dashboard(request):
    """Dashboard pour les enseignants"""
    # Récupérer l'enseignant connecté
    from enseignants.models import Enseignant
    try:
        enseignant = Enseignant.objects.get(user=request.user)
        mes_seances = Seance.objects.filter(enseignant=enseignant).order_by('date', 'heure_debut')[:10]
    except Enseignant.DoesNotExist:
        mes_seances = []
    
    context = {
        'mes_seances': mes_seances,
        'total_seances': Seance.objects.filter(enseignant=enseignant).count() if 'enseignant' in locals() else 0,
        'user_role': 'enseignant',
    }
    return render(request, 'accounts/home_enseignant.html', context)

def etudiant_dashboard(request):
    """Dashboard pour les étudiants - consultation uniquement"""
    context = {
        'user_role': 'etudiant',
    }
    return render(request, 'accounts/home_etudiant.html', context)

def login_view(request):
    """Affiche le formulaire de connexion"""
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role', '')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Déterminer le rôle réel de l'utilisateur
            user_role = None
            if user.is_superuser or user.groups.filter(name='Admin').exists():
                user_role = 'admin'
            elif user.groups.filter(name='Enseignant').exists():
                user_role = 'enseignant'
            elif user.groups.filter(name='Étudiant').exists():
                user_role = 'etudiant'
            
            # Valider que le rôle sélectionné correspond au rôle réel de l'utilisateur
            if role and user_role and role != user_role:
                # Rôle sélectionné ne correspond pas au rôle réel
                role_names = {
                    'admin': 'Administrateur',
                    'enseignant': 'Enseignant',
                    'etudiant': 'Étudiant'
                }
                real_role_name = role_names.get(user_role, user_role)
                selected_role_name = role_names.get(role, role)
                
                messages.error(request, 
                    f'Accès refusé. Vous êtes {real_role_name} mais vous avez essayé de vous connecter en tant que {selected_role_name}. ' +
                    f'Veuillez sélectionner le rôle correct : {real_role_name}.')
                return render(request, 'accounts/login.html')
            
            # S'assurer que les administrateurs sont automatiquement staff
            if (user.is_superuser or user.groups.filter(name='Admin').exists()) and not user.is_staff:
                user.is_staff = True
                user.save(update_fields=['is_staff'])
            
            login(request, user)
            
            # Message de bienvenue personnalisé selon le rôle
            if user.groups.filter(name='Admin').exists() or user.is_superuser:
                messages.success(request, f'Bienvenue Administrateur {user.first_name or user.username}! Accès complet au système.')
            elif user.groups.filter(name='Enseignant').exists():
                messages.success(request, f'Bienvenue {user.first_name or user.username}! Vous pouvez gérer vos séances.')
            elif user.groups.filter(name='Étudiant').exists():
                messages.success(request, f'Bienvenue {user.first_name or user.username}! Consultez votre emploi du temps.')
            else:
                messages.success(request, f'Bienvenue {user.first_name or user.username}!')
            
            return redirect('/')
        else:
            # Message d'erreur personnalisé selon le rôle
            if role == 'admin':
                messages.error(request, 'Identifiant ou mot de passe administrateur incorrect.')
            elif role == 'enseignant':
                messages.error(request, 'Identifiant ou mot de passe enseignant incorrect.')
            elif role == 'etudiant':
                messages.error(request, 'Identifiant ou mot de passe étudiant incorrect.')
            else:
                messages.error(request, 'Identifiant ou mot de passe incorrect.')
    
    return render(request, 'accounts/login.html')


def logout_view(request):
    """Déconnecte l'utilisateur"""
    logout(request)
    messages.success(request, 'Vous avez été déconnecté avec succès.')
    return redirect('/')


@login_required
def profil_view(request):
    """Affiche le profil de l'utilisateur connecté"""
    user = request.user
    profil_data = {
        'username': user.username,
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'date_joined': user.date_joined,
    }
    
    # Récupérer les infos du groupe
    if user.groups.filter(name='Admin').exists() or user.is_superuser:
        profil_data['role'] = 'Administrateur'
        profil_data['icon'] = 'fa-user-shield'
    elif user.groups.filter(name='Enseignant').exists():
        profil_data['role'] = 'Enseignant'
        profil_data['icon'] = 'fa-chalkboard-teacher'
        # Récupérer les infos de l'enseignant
        try:
            from enseignants.models import Enseignant
            enseignant = Enseignant.objects.get(user=user)
            profil_data['nom'] = enseignant.nom
            profil_data['prenom'] = enseignant.prenom
            profil_data['email_prof'] = enseignant.email
        except Enseignant.DoesNotExist:
            pass
    elif user.groups.filter(name='Étudiant').exists():
        profil_data['role'] = 'Étudiant'
        profil_data['icon'] = 'fa-user-graduate'
        # Récupérer les infos de l'étudiant
        try:
            from etudiants.models import Etudiant
            etudiant = Etudiant.objects.get(user=user)
            profil_data['nom'] = etudiant.nom
            profil_data['prenom'] = etudiant.prenom
            profil_data['groupe'] = etudiant.groupe
        except Etudiant.DoesNotExist:
            pass
    else:
        profil_data['role'] = 'Utilisateur'
        profil_data['icon'] = 'fa-user'
    
    context = {
        'profil': profil_data,
    }
    return render(request, 'accounts/profil.html', context)


@login_required
def edit_profil_view(request):
    """Permet de modifier les informations du profil"""
    user = request.user
    
    if request.method == 'POST':
        # Mise à jour des champs User
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.save()
        
        # Mise à jour des champs spécifiques au rôle
        if user.groups.filter(name='Enseignant').exists():
            try:
                from enseignants.models import Enseignant
                enseignant = Enseignant.objects.get(user=user)
                enseignant.prenom = request.POST.get('prenom', enseignant.prenom)
                enseignant.nom = request.POST.get('nom', enseignant.nom)
                enseignant.email = request.POST.get('email_prof', enseignant.email)
                enseignant.save()
            except Enseignant.DoesNotExist:
                pass
        
        elif user.groups.filter(name='Étudiant').exists():
            try:
                from etudiants.models import Etudiant
                etudiant = Etudiant.objects.get(user=user)
                etudiant.prenom = request.POST.get('prenom', etudiant.prenom)
                etudiant.nom = request.POST.get('nom', etudiant.nom)
                etudiant.groupe = request.POST.get('groupe', etudiant.groupe)
                etudiant.save()
            except Etudiant.DoesNotExist:
                pass
        
        messages.success(request, 'Votre profil a été mis à jour avec succès !')
        return redirect('accounts:profil')
    
    # Préparer les données actuelles pour le formulaire
    context = {
        'user': user,
    }
    
    if user.groups.filter(name='Enseignant').exists():
        try:
            from enseignants.models import Enseignant
            enseignant = Enseignant.objects.get(user=user)
            context['profil'] = enseignant
        except Enseignant.DoesNotExist:
            pass
    
    elif user.groups.filter(name='Étudiant').exists():
        try:
            from etudiants.models import Etudiant
            etudiant = Etudiant.objects.get(user=user)
            context['profil'] = etudiant
        except Etudiant.DoesNotExist:
            pass
    
    return render(request, 'accounts/edit_profil.html', context)
