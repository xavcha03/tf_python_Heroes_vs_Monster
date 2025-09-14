#!/usr/bin/env python3
import sys
import os

print("=== Informations sur l'environnement Python ===")
print(f"Version Python: {sys.version}")
print(f"Exécutable Python: {sys.executable}")
print(f"Environnement conda: {os.environ.get('CONDA_DEFAULT_ENV', 'Non défini')}")

try:
    from rich import print
    print("[green]✓ Module 'rich' importé avec succès!")
except ImportError as e:
    print(f"[red]✗ Erreur d'import de 'rich': {e}")

print("=== Test terminé ===")

