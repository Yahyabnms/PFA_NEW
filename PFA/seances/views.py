from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import models
from accounts.decorators_custom import login_required_message
from .models import Seance
from salles.models import Salle
from enseignants.models import Enseignant
from matieres.models import Matiere
from django import forms
from datetime import datetime, timedelta

class SeanceForm(forms.ModelForm):
    class Meta:
        model = Seance
        fields = ['salle', 'enseignant', 'matiere', 'date', 'heure_debut', 'heure_fin']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'heure_debut': forms.TimeInput(attrs={'type': 'time'}),
            'heure_fin': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        salle = cleaned_data.get('salle')
        enseignant = cleaned_data.get('enseignant')
        date = cleaned_data.get('date')
        heure_debut = cleaned_data.get('heure_debut')
        heure_fin = cleaned_data.get('heure_fin')

        if salle and date and heure_debut and heure_fin:
            # Vérifier les conflits pour la salle
            conflits_salle = Seance.objects.filter(
                salle=salle,
                date=date,
            ).exclude(pk=self.instance.pk if self.instance else None).filter(
                models.Q(heure_debut__lt=heure_fin, heure_fin__gt=heure_debut)
            )
            if conflits_salle.exists():
                raise forms.ValidationError("Désolé, cette salle est déjà occupée à cette heure.")

            # Vérifier les conflits pour l'enseignant
            conflits_enseignant = Seance.objects.filter(
                enseignant=enseignant,
                date=date,
            ).exclude(pk=self.instance.pk if self.instance else None).filter(
                models.Q(heure_debut__lt=heure_fin, heure_fin__gt=heure_debut)
            )
            if conflits_enseignant.exists():
                raise forms.ValidationError("Désolé, cet enseignant est déjà occupé à cette heure.")

        return cleaned_data

def is_admin(user):
    """Vérifie si l'utilisateur est admin"""
    return user.is_superuser or user.groups.filter(name='Admin').exists()

@login_required_message
def emploi_du_temps(request):
    """
    Affiche l'emploi du temps hebdomadaire avec possibilité d'ajouter des séances (admin et enseignants).
    """
    # Vérifier si l'utilisateur est admin ou enseignant
    can_edit = is_admin(request.user) or request.user.groups.filter(name='Enseignant').exists()
    
    # Obtenir la semaine actuelle ou celle spécifiée
    semaine = request.GET.get('semaine')
    if semaine:
        try:
            start_date = datetime.strptime(semaine, '%Y-%m-%d').date()
        except ValueError:
            start_date = datetime.now().date()
    else:
        start_date = datetime.now().date()

    # Calculer le début de la semaine (lundi)
    start_date = start_date - timedelta(days=start_date.weekday())

    # Dates de la semaine
    jours = []
    for i in range(7):
        jour = start_date + timedelta(days=i)
        jours.append({
            'date': jour,
            'nom': jour.strftime('%A'),  # Nom du jour
            'seances': Seance.objects.filter(date=jour).order_by('heure_debut')
        })

    # Créneaux horaires (de 8h à 18h)
    creneaux = []
    for heure in range(8, 19):
        creneaux.append(f"{heure:02d}:00")

    # Préparer les données pour le tableau
    emploi_data = []
    for creneau in creneaux:
        ligne = {'heure': creneau, 'jours': []}
        heure_debut = datetime.strptime(creneau, '%H:%M').time()
        heure_fin = (datetime.strptime(creneau, '%H:%M') + timedelta(hours=1)).time()
        
        for jour in jours:
            seances_creneau = jour['seances'].filter(
                heure_debut__lt=heure_fin,
                heure_fin__gt=heure_debut
            )
            ligne['jours'].append({
                'seances': seances_creneau,
                'date': jour['date']
            })
        emploi_data.append(ligne)

    # Formulaire pour ajouter une séance (admin seulement)
    form = None
    if can_edit:
        if request.method == 'POST':
            form = SeanceForm(request.POST)
            if form.is_valid():
                try:
                    form.save()
                    messages.success(request, "Séance ajoutée avec succès.")
                    return redirect('seances:emploi_du_temps')
                except ValidationError as e:
                    messages.error(request, str(e))
            else:
                # Afficher les erreurs du formulaire
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field}: {error}")
        else:
            form = SeanceForm()

    context = {
        'emploi_data': emploi_data,
        'jours': jours,
        'form': form,
        'can_edit': can_edit,
        'semaine_courante': start_date,
        'semaine_suivante': start_date + timedelta(days=7),
        'semaine_precedente': start_date - timedelta(days=7),
    }

    return render(request, 'seances/emploi_du_temps.html', context)

@login_required_message
def liste_seances(request):
    """
    Affiche toutes les séances avec possibilité de filtrer par enseignant ou salle.
    """
    # Récupère toutes les séances, ordonnées par date puis heure de début
    seances = Seance.objects.all().order_by('date', 'heure_debut')
    enseignants = Enseignant.objects.all()
    salles = Salle.objects.all()

    # Filtrage par enseignant et salle via paramètres GET
    enseignant_id = request.GET.get('enseignant')
    salle_id = request.GET.get('salle')

    if enseignant_id:
        seances = seances.filter(enseignant__id=enseignant_id)
    if salle_id:
        seances = seances.filter(salle__id=salle_id)

    # Vérifier si l'utilisateur est admin ou enseignant
    can_edit = is_admin(request.user) or request.user.groups.filter(name='Enseignant').exists()
    
    # Préparer le contexte pour le template
    context = {
        'seances': seances,
        'enseignants': enseignants,
        'salles': salles,
        'can_edit': can_edit
    }

    return render(request, 'seances/liste_seances.html', context)


@login_required_message
def detail_seance(request, pk):
    """Affiche le détail d'une séance"""
    seance = get_object_or_404(Seance, pk=pk)
    context = {'seance': seance}
    return render(request, 'seances/detail_seance.html', context)