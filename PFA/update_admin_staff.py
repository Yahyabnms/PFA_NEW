#!/usr/bin/env python
"""
Script pour mettre à jour tous les administrateurs existants pour qu'ils soient automatiquement staff
Exécutez ce script avec: python update_admin_staff.py
"""

import os
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User, Group

def update_admin_staff_status():
    """Met à jour le statut staff de tous les administrateurs existants"""
    
    print("Mise à jour du statut staff pour les administrateurs...")
    
    # Récupérer le groupe Admin
    admin_group = None
    try:
        admin_group = Group.objects.get(name='Admin')
        print(f"Groupe 'Admin' trouvé avec {admin_group.user_set.count()} utilisateurs")
    except Group.DoesNotExist:
        print("Le groupe 'Admin' n'existe pas.")
        return
    
    # Compteurs
    updated_count = 0
    total_admins = 0
    
    # Mettre à jour les superutilisateurs
    superusers = User.objects.filter(is_superuser=True)
    print(f"\nTraitement des superutilisateurs: {superusers.count()} trouvés")
    
    for user in superusers:
        total_admins += 1
        if not user.is_staff:
            user.is_staff = True
            user.save(update_fields=['is_staff'])
            updated_count += 1
            print(f"✅ Superutilisateur '{user.username}' mis à jour comme staff")
        else:
            print(f"ℹ️  Superutilisateur '{user.username}' est déjà staff")
    
    # Mettre à jour les membres du groupe Admin
    admin_users = admin_group.user_set.all()
    print(f"\nTraitement des membres du groupe Admin: {admin_users.count()} trouvés")
    
    for user in admin_users:
        total_admins += 1
        if not user.is_superuser:  # Éviter de compter deux fois les superutilisaires
            if not user.is_staff:
                user.is_staff = True
                user.save(update_fields=['is_staff'])
                updated_count += 1
                print(f"✅ Administrateur '{user.username}' mis à jour comme staff")
            else:
                print(f"ℹ️  Administrateur '{user.username}' est déjà staff")
    
    print(f"\n📊 Résumé:")
    print(f"   Total administrateurs traités: {total_admins}")
    print(f"   Utilisateurs mis à jour: {updated_count}")
    print(f"   Utilisateurs déjà à jour: {total_admins - updated_count}")
    
    if updated_count > 0:
        print(f"\n✅ {updated_count} administrateur(s) ont été mis à jour automatiquement comme staff!")
    else:
        print(f"\nℹ️  Tous les administrateurs étaient déjà staff.")

def check_current_status():
    """Vérifie le statut actuel de tous les utilisateurs"""
    print("\n" + "="*50)
    print("STATUT ACTUEL DES UTILISATEURS")
    print("="*50)
    
    # Statistiques générales
    total_users = User.objects.count()
    staff_users = User.objects.filter(is_staff=True).count()
    superusers = User.objects.filter(is_superuser=True).count()
    
    print(f"Total utilisateurs: {total_users}")
    print(f"Utilisateurs staff: {staff_users}")
    print(f"Superutilisateurs: {superusers}")
    
    # Détails par groupe
    try:
        admin_group = Group.objects.get(name='Admin')
        admin_users = admin_group.user_set.all()
        
        print(f"\nGroupe Admin ({admin_users.count()} utilisateurs):")
        for user in admin_users:
            status = "STAFF" if user.is_staff else "NON-STAFF"
            super_status = "SUPERUSER" if user.is_superuser else ""
            print(f"  - {user.username}: {status} {super_status}")
    except Group.DoesNotExist:
        print("\nLe groupe 'Admin' n'existe pas.")
    
    # Enseignants
    try:
        enseignant_group = Group.objects.get(name='Enseignant')
        enseignant_users = enseignant_group.user_set.all()
        
        print(f"\nGroupe Enseignant ({enseignant_users.count()} utilisateurs):")
        for user in enseignant_users:
            status = "STAFF" if user.is_staff else "NON-STAFF"
            print(f"  - {user.username}: {status}")
    except Group.DoesNotExist:
        print("\nLe groupe 'Enseignant' n'existe pas.")
    
    # Étudiants
    try:
        etudiant_group = Group.objects.get(name='Étudiant')
        etudiant_users = etudiant_group.user_set.all()
        
        print(f"\nGroupe Étudiant ({etudiant_users.count()} utilisateurs):")
        for user in etudiant_users:
            status = "STAFF" if user.is_staff else "NON-STAFF"
            print(f"  - {user.username}: {status}")
    except Group.DoesNotExist:
        print("\nLe groupe 'Étudiant' n'existe pas.")

if __name__ == '__main__':
    print("🔧 MISE À JOUR AUTOMATIQUE DES ADMINISTRATEURS STAFF")
    print("="*60)
    
    # Vérifier le statut actuel
    check_current_status()
    
    # Mettre à jour les administrateurs
    update_admin_staff_status()
    
    # Vérifier le statut après mise à jour
    print("\n" + "="*60)
    print("STATUT APRÈS MISE À JOUR")
    print("="*60)
    check_current_status()
    
    print("\n✅ Opération terminée!")
    print("Les administrateurs sont maintenant automatiquement des membres du staff.")
