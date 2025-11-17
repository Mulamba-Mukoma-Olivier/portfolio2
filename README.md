# Portfolio Django

Un portfolio personnel développé avec Django.

## Installation

1. Cloner le repository :
```bash
git clone <url-du-repo>
cd portfolio
```

2. Créer un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate
```

3. Installer les dépendances :
```bash
pip install -r requirements.txt
```

4. Appliquer les migrations :
```bash
python manage.py migrate
```

5. Lancer le serveur de développement :
```bash
python manage.py runserver
```

Le site sera accessible à l'adresse http://127.0.0.1:8000/

## Structure du projet

- `portfolio/` : Configuration principale du projet Django
- `main/` : Application principale contenant les vues et templates
- `static/` : Fichiers statiques (CSS, JS, images)
- `media/` : Fichiers médias uploadés
- `templates/` : Templates globaux

## Fonctionnalités

- Page d'accueil
- À propos
- Projets avec détails
- Compétences avec niveaux détaillés
- CV
- Contact

## Technologies utilisées

- Django 5.2.8
- HTML5
- CSS3 (Bootstrap)
- JavaScript
- Font Awesome
