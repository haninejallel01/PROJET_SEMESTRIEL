import sys
import os

# On importe les fonctions de la base de données
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bd_biblio.bd_biblio import (
    creer_table,
    ajouter_livre,
    afficher_livres,
    modifier_livre,
    supprimer_livre,
    rechercher_livre
)

# Initialiser la base de données
def initialiser():
    creer_table()

# Ajouter un livre
def ajouter(titre, auteur, categorie, annee, quantite):
    if titre == "" or auteur == "" or categorie == "":
        return False, "❌ Titre, auteur et catégorie sont obligatoires !"
    ajouter_livre(titre, auteur, categorie, annee, quantite)
    return True, f" Livre '{titre}' ajouté avec succès !"

# Afficher tous les livres
def afficher():
    return afficher_livres()

# Modifier un livre
def modifier(id_livre, titre, auteur, categorie, annee, quantite, statut):
    if titre == "" or auteur == "" or categorie == "":
        return False, "❌ Titre, auteur et catégorie sont obligatoires !"
    modifier_livre(id_livre, titre, auteur, categorie, annee, quantite, statut)
    return True, f" Livre modifié avec succès !"

# Supprimer un livre
def supprimer(id_livre):
    if id_livre == "":
        return False, "❌ ID du livre est obligatoire !"
    supprimer_livre(id_livre)
    return True, f" Livre supprimé avec succès !"

# Rechercher un livre
def rechercher(mot_cle):
    if mot_cle == "":
        return afficher_livres()
    return rechercher_livre(mot_cle)




