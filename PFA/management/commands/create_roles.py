from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from salles.models import Salle
from enseignants.models import Enseignant
from etudiants.models import Etudiant
from matieres.models import Matiere
from seances.models import Seance


class Command(BaseCommand):
    help = 'Crée les groupes de rôles utilisateurs avec les permissions appropriées'

    def handle(self, *args, **options):
        # Création des groupes
        admin_group, created = Group.objects.get_or_create(name='Admin')
        enseignant_group, created = Group.objects.get_or_create(name='Enseignant')
        etudiant_group, created = Group.objects.get_or_create(name='Etudiant')
        
        # Permissions pour les modèles
        content_types = {
            'salle': ContentType.objects.get_for_model(Salle),
            'enseignant': ContentType.objects.get_for_model(Enseignant),
            'etudiant': ContentType.objects.get_for_model(Etudiant),
            'matiere': ContentType.objects.get_for_model(Matiere),
            'seance': ContentType.objects.get_for_model(Seance),
        }
        
        # Récupérer toutes les permissions
        permissions = {
            'salle': Permission.objects.filter(content_type=content_types['salle']),
            'enseignant': Permission.objects.filter(content_type=content_types['enseignant']),
            'etudiant': Permission.objects.filter(content_type=content_types['etudiant']),
            'matiere': Permission.objects.filter(content_type=content_types['matiere']),
            'seance': Permission.objects.filter(content_type=content_types['seance']),
        }
        
        # Permissions Admin (toutes les permissions)
        for model_perms in permissions.values():
            admin_group.permissions.add(*model_perms)
        
        # Permissions Enseignant
        # Peut voir et modifier les séances
        enseignant_group.permissions.add(
            *permissions['seance'].filter(codename__in=['view_seance', 'change_seance', 'add_seance'])
        )
        # Peut voir les salles, enseignants, matières, étudiants
        enseignant_group.permissions.add(
            *permissions['salle'].filter(codename='view_salle'),
            *permissions['enseignant'].filter(codename='view_enseignant'),
            *permissions['matiere'].filter(codename='view_matiere'),
            *permissions['etudiant'].filter(codename='view_etudiant')
        )
        
        # Permissions Étudiant
        # Peut seulement voir
        for model_perms in permissions.values():
            etudiant_group.permissions.add(
                *model_perms.filter(codename='view_')
            )
        
        self.stdout.write(
            self.style.SUCCESS('Groupes et permissions créés avec succès!')
        )
        self.stdout.write(f'Admin: {admin_group.permissions.count()} permissions')
        self.stdout.write(f'Enseignant: {enseignant_group.permissions.count()} permissions')
        self.stdout.write(f'Étudiant: {etudiant_group.permissions.count()} permissions')
