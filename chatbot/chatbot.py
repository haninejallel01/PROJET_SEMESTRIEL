import sys
import os

# Ajouter le dossier principal du projet au PATH
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bd_biblio.bd_biblio import afficher_livres
from google import genai
from config import GEMINI_API_KEY

# Connexion à Gemini
client = genai.Client(api_key=GEMINI_API_KEY)


def get_livres_context():
    livres = afficher_livres()

    if not livres:
        return "La bibliothèque est vide."

    contexte = "Liste des livres de la bibliothèque :\n\n"

    for livre in livres:
        contexte += (
            f"Titre : {livre[1]}\n"
            f"Auteur : {livre[2]}\n"
            f"Catégorie : {livre[3]}\n"
            f"Année : {livre[4]}\n"
            f"Quantité : {livre[5]}\n"
            f"Statut : {livre[6]}\n\n"
        )

    return contexte


def poser_question(question):
    contexte = get_livres_context()

    prompt = f"""
Tu es un assistant de bibliothèque pour enfants.

Réponds en français simple.

Informations disponibles :

{contexte}

Question : {question}

Réponse :
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Erreur Gemini : {e}"


# Test du chatbot
if __name__ == "__main__":

    print("=== Chatbot Bibliothèque ===")
    print("Tape 'quit' pour quitter.\n")

    while True:

        question = input("Vous : ")

        if question.lower() in ["quit", "exit", "q"]:
            break

        reponse = poser_question(question)

        print("\nAssistant :", reponse)
        print()