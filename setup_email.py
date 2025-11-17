#!/usr/bin/env python
"""
Script pour créer et appliquer les migrations du modèle Contact
"""
import os
import sys

def main():
    print("=" * 60)
    print("Configuration de l'envoi d'emails - Création des migrations")
    print("=" * 60)
    print()
    
    print("Étape 1/2: Création des migrations...")
    os.system("python manage.py makemigrations")
    print()
    
    print("Étape 2/2: Application des migrations...")
    os.system("python manage.py migrate")
    print()
    
    print("=" * 60)
    print("✅ Migrations terminées avec succès!")
    print("=" * 60)
    print()
    print("📝 Prochaines étapes:")
    print()
    print("1. Configurez vos identifiants email dans portfolio/settings.py")
    print("   EMAIL_HOST_USER = 'votre-email@gmail.com'")
    print("   EMAIL_HOST_PASSWORD = 'mot-de-passe-application'")
    print("   ADMIN_EMAIL = 'votre-email@gmail.com'")
    print()
    print("2. Pour le mode développement (emails dans la console):")
    print("   Décommentez: EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'")
    print()
    print("3. Lancez le serveur:")
    print("   python manage.py runserver")
    print()
    print("4. Testez le formulaire:")
    print("   http://127.0.0.1:8000/contact/")
    print()
    print("5. Consultez les messages reçus dans l'admin:")
    print("   http://127.0.0.1:8000/admin/main/contact/")
    print()
    print("📖 Pour plus d'informations, consultez GUIDE_EMAIL.md")
    print("=" * 60)

if __name__ == "__main__":
    main()
