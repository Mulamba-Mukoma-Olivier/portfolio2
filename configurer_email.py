#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script de configuration des emails pour Django Portfolio
Ce script vous aide à configurer rapidement l'envoi d'emails via Gmail
"""

import os
import sys

def main():
    print("=" * 60)
    print("CONFIGURATION EMAIL GMAIL - PORTFOLIO DJANGO")
    print("=" * 60)
    print()
    print("⚠️  IMPORTANT: Vous devez d'abord créer un mot de passe d'application Gmail")
    print()
    print("Comment obtenir un mot de passe d'application Gmail:")
    print("1. Allez sur: https://myaccount.google.com/security")
    print("2. Activez la 'Validation en deux étapes'")
    print("3. Cherchez 'Mots de passe des applications' (App passwords)")
    print("4. Créez un mot de passe pour 'Django Portfolio'")
    print("5. Copiez le mot de passe de 16 caractères")
    print()
    print("-" * 60)
    print()
    
    # Demander l'email
    email = input("📧 Entrez votre adresse Gmail: ").strip()
    
    if not email or '@gmail.com' not in email:
        print("❌ Erreur: Veuillez entrer une adresse Gmail valide")
        sys.exit(1)
    
    # Demander le mot de passe d'application
    print()
    print("🔑 Entrez votre mot de passe d'application Gmail")
    print("   (Format: xxxx xxxx xxxx xxxx - 16 caractères)")
    password = input("   Mot de passe: ").strip()
    
    if not password or len(password.replace(' ', '')) < 16:
        print("❌ Erreur: Le mot de passe d'application doit avoir 16 caractères")
        sys.exit(1)
    
    # Lire le fichier settings.py
    settings_path = os.path.join(os.path.dirname(__file__), 'portfolio', 'settings.py')
    
    try:
        with open(settings_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Erreur lors de la lecture de settings.py: {e}")
        sys.exit(1)
    
    # Remplacer les valeurs
    content = content.replace(
        "EMAIL_HOST_USER = 'votre-email@gmail.com'",
        f"EMAIL_HOST_USER = '{email}'"
    )
    content = content.replace(
        "EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'",
        f"EMAIL_HOST_PASSWORD = '{password}'"
    )
    content = content.replace(
        "DEFAULT_FROM_EMAIL = 'votre-email@gmail.com'",
        f"DEFAULT_FROM_EMAIL = '{email}'"
    )
    content = content.replace(
        "ADMIN_EMAIL = 'votre-email@gmail.com'",
        f"ADMIN_EMAIL = '{email}'"
    )
    
    # Sauvegarder
    try:
        with open(settings_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print()
        print("=" * 60)
        print("✅ CONFIGURATION RÉUSSIE!")
        print("=" * 60)
        print()
        print(f"📧 Email configuré: {email}")
        print(f"🔑 Mot de passe: {'*' * len(password)}")
        print()
        print("📋 Prochaines étapes:")
        print("1. Redémarrez votre serveur Django (Ctrl+C puis python manage.py runserver)")
        print("2. Allez sur http://127.0.0.1:8000/contact/")
        print("3. Envoyez un message de test")
        print("4. Vérifiez votre boîte mail (et le dossier Spam!)")
        print()
        print("=" * 60)
    except Exception as e:
        print(f"❌ Erreur lors de l'écriture de settings.py: {e}")
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Configuration annulée")
        sys.exit(1)
