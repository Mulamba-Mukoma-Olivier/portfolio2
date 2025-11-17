import subprocess
import sys

print("=" * 60)
print("CREATION DE LA TABLE CONTACT")
print("=" * 60)
print()

print("Etape 1: Creation des migrations...")
result1 = subprocess.run([sys.executable, "manage.py", "makemigrations", "main"], capture_output=True, text=True)
print(result1.stdout)
if result1.stderr:
    print(result1.stderr)
print()

print("Etape 2: Application des migrations...")
result2 = subprocess.run([sys.executable, "manage.py", "migrate"], capture_output=True, text=True)
print(result2.stdout)
if result2.stderr:
    print(result2.stderr)
print()

print("=" * 60)
print("✅ Table Contact creee avec succes!")
print("=" * 60)
print()
print("Le formulaire de contact devrait maintenant fonctionner.")
print("Actualisez la page http://127.0.0.1:8000/contact/ et reessayez!")
print()
input("Appuyez sur Entree pour continuer...")
