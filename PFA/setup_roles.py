#!/usr/bin/env python
"""
Script pour créer les groupes de rôles utilisateurs
Exécutez ce script avec: python setup_roles.py
"""

import os
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from salles.models import Salle
from enseignants.models import Enseignant
from etudiants.models import Etudiant
from matieres.models import Matiere
from seances.models import Seance
from accounts.models import CustomUser


def create_roles():
    """Crée les rôles et assigne les permissions nécessaires."""
    roles = [
        ('admin', 'Administrateur'),
        ('enseignant', 'Enseignant'),
        ('etudiant', 'Étudiant')
    ]

    for role_name, role_description in roles:
        group, created = Group.objects.get_or_create(name=role_name)
        if created:
            print(f"Rôle '{role_name}' créé avec succès.")
        else:
            print(f"Rôle '{role_name}' existe déjà.")

        # Exemple : Ajouter des permissions spécifiques à chaque rôle
        if role_name == 'admin':
            permissions = Permission.objects.all()
        elif role_name == 'enseignant':
            permissions = Permission.objects.filter(codename__startswith='view_')
        elif role_name == 'etudiant':
            permissions = Permission.objects.filter(codename__in=['view_seance', 'view_matiere'])

        group.permissions.set(permissions)
        group.save()
        print(f"Permissions assignées au rôle '{role_name}'.")

    print("\n✅ Groupes et permissions créés avec succès!")


if __name__ == "__main__":
    create_roles()
    print("Tous les rôles ont été créés et configurés avec succès.")
