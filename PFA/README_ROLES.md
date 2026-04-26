# Système de Gestion des Rôles Utilisateurs

Ce document explique comment utiliser le système de gestion des rôles dans Django Admin.

## 🎯 Rôles Disponibles

### 1. **Admin**
- **Permissions**: Accès complet à toutes les fonctionnalités
- **Droits**: Créer, modifier, supprimer tous les modèles (salles, enseignants, étudiants, matières, séances)
- **Utilisation**: Pour les administrateurs système

### 2. **Enseignant**
- **Permissions**: 
  - Voir les salles, enseignants, matières, étudiants (lecture seule)
  - Créer, voir, modifier les séances
- **Droits**: Gestion des séances de cours
- **Utilisation**: Pour les enseignants qui gèrent leur emploi du temps

### 3. **Étudiant**
- **Permissions**: Vue uniquement sur tous les modèles
- **Droits**: Consulter l'emploi du temps et les informations
- **Utilisation**: Pour les étudiants qui consultent uniquement

## 🚀 Installation

### 1. Initialisation des rôles
Exécutez le script pour créer les groupes et permissions:

```bash
python setup_roles.py
```

### 2. Accès à Django Admin
Allez sur: http://127.0.0.1:8000/admin/

## 📋 Utilisation dans Django Admin

### Créer un utilisateur avec un rôle (Méthode 1 - Formulaire simplifié)

1. **Connectez-vous** à Django Admin avec un compte superutilisateur
2. **Allez dans "Users"** et cliquez sur "ADD USER"
3. **Remplissez les informations**:
   - **Username**: Nom d'utilisateur
   - **Rôle**: Sélectionnez le rôle (Admin, Enseignant, ou Étudiant)
   - **Password**: Mot de passe
   - **Informations personnelles**: Email, nom, prénom
4. **Cliquez sur "SAVE"** - L'utilisateur sera automatiquement ajouté au groupe correspondant

### Créer un utilisateur avec un rôle (Méthode 2 - Groupes manuels)

1. **Connectez-vous** à Django Admin avec un compte superutilisateur
2. **Allez dans "Users"** pour créer un nouvel utilisateur
3. **Remplissez les informations** de base (username, email, nom, prénom)
4. **Assignez un rôle** dans la section "Rôles et Permissions":
   - Cochez le groupe approprié (Admin, Enseignant, ou Étudiant)
5. **Enregistrez** l'utilisateur

### Actions rapides

Pour assigner rapidement des rôles à plusieurs utilisateurs:

1. **Sélectionnez** les utilisateurs dans la liste
2. **Choisissez l'action** dans le menu déroulant:
   - "Ajouter au groupe Admin"
   - "Ajouter au groupe Enseignant" 
   - "Ajouter au groupe Étudiant"
3. **Cliquez sur "Go"**

### Gestion des groupes

1. **Allez dans "Groups"** pour voir tous les groupes
2. **Vérifiez les permissions** de chaque groupe
3. **Consultez le nombre** d'utilisateurs par groupe

## 🔧 Personnalisation

### Modifier les permissions

Pour ajuster les permissions d'un rôle:

1. **Allez dans "Groups"**
2. **Cliquez sur le groupe** à modifier
3. **Cochez/décochez** les permissions souhaitées
4. **Enregistrez** les modifications

### Ajouter un nouveau rôle

1. **Créez un nouveau groupe** dans "Groups"
2. **Configurez les permissions** appropriées
3. **Ajoutez le groupe** aux utilisateurs souhaités

## 🛡️ Sécurité et Authentification

### Contrôle d'accès par rôle
- Les **superutilisateurs** ont toujours tous les droits
- Les **permissions de groupe** s'appliquent en plus des permissions individuelles
- Un utilisateur peut **appartenir à plusieurs groupes**
- **Seuls les membres du staff (is_staff=True)** peuvent :
  - Ajouter des utilisateurs
  - Modifier des utilisateurs  
  - Supprimer des utilisateurs
  - Gérer les groupes
- Les utilisateurs non-staff peuvent uniquement consulter les informations selon leur rôle

### Restrictions d'accès automatiques
**Administrateur** :
- ✅ Accès à toutes les pages (admin, enseignants, étudiants, salles, matières, séances)
- ✅ Accès complet à Django Admin

**Enseignant** :
- ✅ Accès aux pages séances, salles, matières, enseignants
- ❌ **Accès refusé** aux pages étudiants (/etudiants/*)
- ❌ **Accès refusé** à Django Admin (/admin/*)
- ❌ **Accès refusé** à la gestion des utilisateurs (/admin/auth/user/*)

**Étudiant** :
- ✅ Accès aux pages séances, salles, matières, étudiants (lecture seule)
- ❌ **Accès refusé** aux pages enseignants (/enseignants/*)
- ❌ **Accès refusé** à Django Admin (/admin/*)
- ❌ **Accès refusé** à toute modification

### Messages d'erreur
- Messages d'erreur contextuels selon le rôle lors des tentatives d'accès non autorisées
- Redirection automatique vers la page d'accueil en cas d'accès refusé
- Messages clairs indiquant les permissions manquantes

### 📚 Restrictions spécifiques par modèle

**Étudiants** :
- **Admin** : Peut ajouter, modifier, supprimer, voir
- **Enseignant** : Peut modifier, voir (pas d'ajout ni suppression)
- **Étudiant** : Peut seulement voir

**Enseignants** :
- **Admin** : Peut ajouter, modifier, supprimer, voir
- **Enseignant** : Peut modifier, voir (pas d'ajout ni suppression)
- **Étudiant** : Peut seulement voir

**Salles** :
- **Admin** : Peut ajouter, modifier, supprimer, voir
- **Enseignant** : Peut modifier, voir (pas d'ajout ni suppression)
- **Étudiant** : Peut seulement voir

**Matières** :
- **Admin** : Peut ajouter, modifier, supprimer, voir
- **Enseignant** : Peut modifier, voir (pas d'ajout ni suppression)
- **Étudiant** : Peut seulement voir

**Séances** :
- **Admin** : Peut ajouter, modifier, supprimer, voir
- **Enseignant** : Peut ajouter, modifier, voir (pas de suppression)
- **Étudiant** : Peut seulement voir

## 📞 Support

En cas de problème:
1. Vérifiez que le script `setup_roles.py` a été exécuté
2. Redémarrez le serveur Django
3. Contactez l'administrateur système
