# PFA - Projet Django

Ce projet est une application Django pour la gestion des séances, enseignants, étudiants, matières et salles.

## Installation

1. Clonez le dépôt :
   ```
   git clone https://github.com/iliassrerhaib/PFA.git
   cd PFA
   ```

2. Créez un environnement virtuel :
   ```
   python -m venv env
   source env/bin/activate  # Sur Windows : env\Scripts\activate
   ```

3. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```

4. Appliquez les migrations :
   ```
   python manage.py migrate
   ```

5. Lancez le serveur :
   ```
   python manage.py runserver
   ```

## Fonctionnalités

- Gestion des enseignants
- Gestion des étudiants
- Gestion des matières
- Gestion des salles
- Gestion des séances

## Technologies utilisées

- Django
- SQLite
- HTML/CSS/JavaScript
