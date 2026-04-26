from django.shortcuts import render, get_object_or_404
from accounts.decorators_custom import login_required_message, etudiant_readonly
from .models import Matiere
from seances.models import Seance


def is_admin(user):
    """Vérifie si l'utilisateur est admin"""
    return user.is_superuser or user.groups.filter(name='Admin').exists()


@login_required_message
@etudiant_readonly
def liste_matieres(request):
    """Affiche la liste de toutes les matières"""
    matieres = Matiere.objects.all().order_by('nom')
    
    # Vérifier si l'utilisateur peut modifier
    can_edit = is_admin(request.user)
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        matieres = matieres.filter(nom__icontains=search)
    
    context = {
        'matieres': matieres,
        'search': search,
        'can_edit': can_edit,
    }
    
    return render(request, 'matieres/liste_matieres.html', context)


@login_required_message
@etudiant_readonly
def detail_matiere(request, pk):
    """Affiche le détail d'une matière"""
    matiere = get_object_or_404(Matiere, pk=pk)
    seances = Seance.objects.filter(matiere=matiere).order_by('date', 'heure_debut')
    
    context = {
        'matiere': matiere,
        'seances': seances,
    }
    
    return render(request, 'matieres/detail_matiere.html', context)
