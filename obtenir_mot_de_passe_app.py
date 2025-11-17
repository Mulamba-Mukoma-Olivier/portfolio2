#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script pour obtenir un mot de passe d'application Gmail
"""

import webbrowser
import time

print("=" * 70)
print("🔑 OBTENIR UN MOT DE PASSE D'APPLICATION GMAIL")
print("=" * 70)
print()
print("⚠️  PROBLÈME ACTUEL:")
print("Gmail bloque votre mot de passe normal pour des raisons de sécurité.")
print("Vous DEVEZ créer un mot de passe d'application.")
print()
print("=" * 70)
print()

input("Appuyez sur ENTRÉE pour ouvrir la page de sécurité Gmail...")

# Ouvrir la page de sécurité Google
webbrowser.open("https://myaccount.google.com/security")

print()
print("📋 INSTRUCTIONS ÉTAPE PAR ÉTAPE:")
print()
print("1️⃣  Sur la page qui vient de s'ouvrir, cherchez:")
print("    'Validation en deux étapes' (2-Step Verification)")
print()
print("2️⃣  Cliquez dessus et ACTIVEZ-LA si ce n'est pas déjà fait")
print("    (Vous devrez peut-être entrer votre mot de passe)")
print()
print("3️⃣  Une fois activée, retournez sur:")
print("    https://myaccount.google.com/security")
print()
print("4️⃣  Cherchez 'Mots de passe des applications' (App passwords)")
print("    Note: Vous ne le verrez que si la validation en 2 étapes est activée!")
print()
print("5️⃣  Cliquez sur 'Mots de passe des applications'")
print()
print("6️⃣  Sélectionnez:")
print("    - App: Autre (nom personnalisé)")
print("    - Tapez: Django Portfolio")
print()
print("7️⃣  Cliquez sur 'GÉNÉRER'")
print()
print("8️⃣  Google affichera un mot de passe de 16 caractères")
print("    Format: xxxx xxxx xxxx xxxx")
print("    ⚠️  COPIEZ-LE MAINTENANT!")
print()
print("=" * 70)
print()

print("Une fois que vous avez le mot de passe d'application:")
print()
mot_de_passe = input("📝 Collez le mot de passe d'application ici (ou appuyez sur ENTRÉE pour le faire plus tard): ").strip()

if mot_de_passe:
    # Lire le fichier .env
    try:
        with open('.env', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Modifier la ligne du mot de passe
        new_lines = []
        for line in lines:
            if line.startswith('EMAIL_HOST_PASSWORD='):
                new_lines.append(f'EMAIL_HOST_PASSWORD={mot_de_passe}\n')
            else:
                new_lines.append(line)
        
        # Sauvegarder
        with open('.env', 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        
        print()
        print("✅ Mot de passe mis à jour dans .env!")
        print()
        print("🔄 REDÉMARREZ MAINTENANT votre serveur Django:")
        print("   1. Arrêtez-le (Ctrl+C)")
        print("   2. Relancez: python manage.py runserver")
        print()
        print("🧪 Puis testez le formulaire de contact!")
        print()
    except Exception as e:
        print(f"❌ Erreur: {e}")
        print()
        print("Modifiez manuellement le fichier .env:")
        print(f"EMAIL_HOST_PASSWORD={mot_de_passe}")
else:
    print()
    print("📝 Pour modifier le mot de passe plus tard:")
    print()
    print("1. Ouvrez le fichier .env avec un éditeur de texte")
    print("2. Modifiez la ligne:")
    print("   EMAIL_HOST_PASSWORD=votre-mot-de-passe-application")
    print("3. Sauvegardez")
    print("4. Redémarrez le serveur Django")
    print()

print("=" * 70)
input("\nAppuyez sur ENTRÉE pour fermer...")
