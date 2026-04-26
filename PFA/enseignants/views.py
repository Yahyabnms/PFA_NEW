from django.shortcuts import render, get_object_or_404
from .models import Enseignant
from seances.models import Seance
from accounts.decorators import enseignant_required
from accounts.decorators_custom import login_required_message, etudiant_readonly


def is_admin(user):
    """Vérifie si l'utilisateur est admin"""
    return user.is_superuser or user.groups.filter(name='Admin').exists()


@login_required_message
@etudiant_readonly
@enseignant_required
def liste_enseignants(request):
    """Affiche la liste de tous les enseignants"""
    enseignants = Enseignant.objects.all().order_by('nom', 'prenom')
    
    # Vérifier si l'utilisateur peut modifier
    can_edit = is_admin(request.user)
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        from django.db.models import Q
        enseignants = enseignants.filter(
            Q(nom__icontains=search) | Q(prenom__icontains=search) | Q(email__icontains=search)
        )
    
    context = {
        'enseignants': enseignants,
        'search': search,
        'can_edit': can_edit,
    }
    
    return render(request, 'enseignants/liste_enseignants.html', context)


@login_required_message
@etudiant_readonly
@enseignant_required
def detail_enseignant(request, pk):
    """Affiche le détail d'un enseignant"""
    enseignant = get_object_or_404(Enseignant, pk=pk)
    seances = Seance.objects.filter(enseignant=enseignant).order_by('date', 'heure_debut')
    
    context = {
        'enseignant': enseignant,
        'seances': seances,
    }
    
    return render(request, 'enseignants/detail_enseignant.html', context)
