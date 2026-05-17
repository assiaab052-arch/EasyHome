# EasyHome - Plateforme de réservation de logements

EasyHome est une application web moderne de gestion et de réservation de logements, inspirée des plateformes professionnelles comme Airbnb. Elle permet aux propriétaires de publier leurs annonces et aux locataires de chercher, de réserver et de gérer leurs séjours.

## Technologies Utilisées

- **Backend :** Django 6.0, Python 3.14
- **Base de données :** SQLite (par défaut, configurable vers PostgreSQL)
- **Frontend :** HTML5, CSS3 (Vanilla avec variables CSS pour le mode sombre), JavaScript
- **Icônes :** FontAwesome 6
- **Polices :** Google Fonts (Inter, Outfit)

## Fonctionnalités Principales

### Pour les Locataires :
- Recherche de logements avec filtres (ville, type, prix maximum).
- Consultation détaillée des annonces (galerie photos, description, équipements).
- Réservation en ligne avec sélection des dates.
- Gestion des favoris.
- Tableau de bord personnalisé pour suivre ses réservations.

### Pour les Propriétaires :
- Publication de nouvelles annonces avec upload de plusieurs photos.
- Modification et suppression de ses logements.
- Gestion des demandes de réservation (visualisation du statut).
- Tableau de bord récapitulatif.

### Globales :
- Interface "Glassmorphism" moderne et responsive (Mobile/Desktop).
- Mode sombre/clair dynamique.
- Système d'authentification robuste avec gestion de profils.
- Espace Administrateur complet généré par Django.

## Installation et Lancement

Suivez ces étapes pour exécuter le projet localement :

1. **Prérequis** : Assurez-vous d'avoir Python et `pip` installés sur votre machine.

2. **Se rendre dans le dossier du projet** :
   Ouvrez votre terminal et naviguez vers le dossier du projet :
   ```bash
   cd C:\Users\user\.gemini\antigravity\scratch\EasyHome
   ```

3. **Installer les dépendances** :
   ```bash
   pip install django pillow
   ```

4. **Appliquer les migrations de la base de données** :
   *(Déjà effectué, mais utile en cas de reset)*
   ```bash
   python manage.py migrate
   ```

5. **Créer un super utilisateur (Administrateur)** (Optionnel mais recommandé) :
   ```bash
   python manage.py createsuperuser
   ```
   Suivez les instructions pour définir un nom d'utilisateur, un email et un mot de passe.

6. **Lancer le serveur de développement** :
   ```bash
   python manage.py runserver
   ```

7. **Accéder à l'application** :
   - Application principale : [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - Interface Administrateur : [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Structure du Projet

- `easyhome/` : Configuration globale du projet (settings.py, urls.py).
- `core/` : L'application principale contenant la logique métier.
  - `models.py` : Modèles de la base de données (User, Property, Booking...).
  - `views.py` : Contrôleurs gérant les requêtes et l'affichage.
  - `forms.py` : Formulaires Django pour l'authentification et les entités.
  - `urls.py` : Routes spécifiques à l'application.
- `templates/` : Fichiers HTML organisés par dossiers (`auth/`, `dashboard/`, `property/`).
- `static/` : Ressources statiques (CSS, JS, images).
- `media/` : Dossier généré automatiquement pour stocker les photos uploadées par les utilisateurs.
