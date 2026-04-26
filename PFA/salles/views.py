from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from accounts.decorators_custom import login_required_message, etudiant_readonly
from .models import Salle
from seances.models import Seance


def is_admin(user):
    """Vérifie si l'utilisateur est admin"""
    return user.is_superuser or user.groups.filter(name='Admin').exists()


@login_required_message
@etudiant_readonly
def liste_salles(request):
    """Affiche la liste de toutes les salles"""
    salles = Salle.objects.all().order_by('nom')
    
    # Vérifier si l'utilisateur peut modifier
    can_edit = is_admin(request.user)
    
    # Filtres optionnels
    type_salle = request.GET.get('type_salle')
    search = request.GET.get('search', '')
    
    if type_salle:
        salles = salles.filter(type_salle=type_salle)
    if search:
        salles = salles.filter(nom__icontains=search)
    
    # Types disponibles
    types = Salle.objects.values_list('type_salle', flat=True).distinct()
    
    context = {
        'salles': salles,
        'types': types,
        'type_selected': type_salle,
        'search': search,
        'can_edit': can_edit,
    }
    
    return render(request, 'salles/liste_salles.html', context)


@login_required_message
@etudiant_readonly
def detail_salle(request, pk):
    """Affiche le détail d'une salle"""
    salle = get_object_or_404(Salle, pk=pk)
    seances = Seance.objects.filter(salle=salle).order_by('date', 'heure_debut')
    
    context = {
        'salle': salle,
        'seances': seances,
    }
    
    return render(request, 'salles/detail_salle.html', context)


@login_required_message
@etudiant_readonly
def verifier_disponibilite(request):
    """Vérifie les salles disponibles pour une date et heure données"""
    salles_disponibles = []
    date_recherche = None
    heure_debut = None
    heure_fin = None
    
    if request.method == 'POST':
        date_recherche = request.POST.get('date')
        heure_debut = request.POST.get('heure_debut')
        heure_fin = request.POST.get('heure_fin')
        
        if date_recherche and heure_debut and heure_fin:
            from datetime import datetime
            date_recherche = datetime.strptime(date_recherche, '%Y-%m-%d').date()
            heure_debut = datetime.strptime(heure_debut, '%H:%M').time()
            heure_fin = datetime.strptime(heure_fin, '%H:%M').time()
            
            # Récupérer toutes les salles
            toutes_salles = Salle.objects.all()
            
            # Filtrer les salles disponibles
            for salle in toutes_salles:
                # Vérifier s'il y a des conflits
                conflits = Seance.objects.filter(
                    salle=salle,
                    date=date_recherche,
                ).filter(
                    Q(heure_debut__lt=heure_fin, heure_fin__gt=heure_debut)
                )
                
                if not conflits.exists():
                    salles_disponibles.append(salle)
    
    context = {
        'salles_disponibles': salles_disponibles,
        'date_recherche': date_recherche,
        'heure_debut': heure_debut,
        'heure_fin': heure_fin,
    }
    
    return render(request, 'salles/verifier_disponibilite.html', context)
