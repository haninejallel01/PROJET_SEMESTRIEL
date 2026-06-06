# main.py
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from gestionnaire.gestionnaire import initialiser, afficher

# On initialise la base de données
initialiser()

# On affiche tous les livres
livres = afficher()
print("\n Bibliothèque pour Enfants :")
print("-" * 90)
for livre in livres:
    print(f"ID: {livre[0]} | Titre: {livre[1]} | Catégorie: {livre[3]} | Statut: {livre[6]}")
print("-" * 90)
print(f"\n Total : {len(livres)} livres dans la bibliothèque !")