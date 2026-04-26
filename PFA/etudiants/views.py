from django.shortcuts import render, get_object_or_404
from .models import Etudiant
from accounts.decorators import etudiant_required
from accounts.decorators_custom import login_required_message, etudiant_readonly


def is_admin(user):
    """Vérifie si l'utilisateur est admin"""
    return user.is_superuser or user.groups.filter(name='Admin').exists()


@login_required_message
@etudiant_required
@etudiant_readonly
def liste_etudiants(request):
    """Affiche la liste de tous les étudiants"""
    etudiants = Etudiant.objects.all().order_by('nom', 'prenom')
    
    # Vérifier si l'utilisateur peut modifier
    can_edit = is_admin(request.user)
    
    # Filtres optionnels
    groupe = request.GET.get('groupe')
    search = request.GET.get('search', '')
    
    if groupe:
        etudiants = etudiants.filter(groupe=groupe)
    if search:
        from django.db.models import Q
        etudiants = etudiants.filter(
            Q(nom__icontains=search) | Q(prenom__icontains=search) | Q(groupe__icontains=search)
        )
    
    # Groupes disponibles
    groupes = Etudiant.objects.values_list('groupe', flat=True).distinct()
    
    context = {
        'etudiants': etudiants,
        'groupes': groupes,
        'groupe_selected': groupe,
        'search': search,
        'can_edit': can_edit,
    }
    
    return render(request, 'etudiants/liste_etudiants.html', context)


@login_required_message
@etudiant_required
@etudiant_readonly
def detail_etudiant(request, pk):
    """Affiche le détail d'un étudiant"""
    etudiant = get_object_or_404(Etudiant, pk=pk)
    context = {'etudiant': etudiant}
    return render(request, 'etudiants/detail_etudiant.html', context)
