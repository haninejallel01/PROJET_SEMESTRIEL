# bd_biblio.py
# Base de donnees SQLite pour la Bibliotheque pour Enfants
# date : 2026

import sqlite3
import os

# Chemin vers la base de donnees
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bibliotheque.db")

# -----------------------------------------------
# CONNEXION a la base de donnees
# -----------------------------------------------
def connexion():
    conn = sqlite3.connect(DB_PATH)
    return conn

# -----------------------------------------------
# CREER LA TABLE livres
# -----------------------------------------------
def creer_table():
    conn = connexion()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livres (
            id_livre  INTEGER PRIMARY KEY AUTOINCREMENT,
            titre     TEXT NOT NULL,
            auteur    TEXT NOT NULL,
            categorie TEXT NOT NULL,
            annee     INTEGER,
            quantite  INTEGER DEFAULT 1,
            statut    TEXT DEFAULT 'disponible'
        )
    """)
    conn.commit()
    conn.close()

# -----------------------------------------------
# AJOUTER UN LIVRE (Create)
# -----------------------------------------------
def ajouter_livre(titre, auteur, categorie, annee, quantite):
    conn = connexion()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO livres (titre, auteur, categorie, annee, quantite, statut)
        VALUES (?, ?, ?, ?, ?, 'disponible')
    """, (titre, auteur, categorie, annee, quantite))
    conn.commit()
    conn.close()

# -----------------------------------------------
# AFFICHER TOUS LES LIVRES (Read)
# -----------------------------------------------
def afficher_livres():
    conn = connexion()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM livres")
    livres = cursor.fetchall()
    conn.close()
    return livres

# -----------------------------------------------
# MODIFIER UN LIVRE (Update)
# -----------------------------------------------
def modifier_livre(id_livre, titre, auteur, categorie, annee, quantite, statut):
    conn = connexion()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE livres
        SET titre=?, auteur=?, categorie=?, annee=?, quantite=?, statut=?
        WHERE id_livre=?
    """, (titre, auteur, categorie, annee, quantite, statut, id_livre))
    conn.commit()
    conn.close()

# -----------------------------------------------
# SUPPRIMER UN LIVRE (Delete)
# -----------------------------------------------
def supprimer_livre(id_livre):
    conn = connexion()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM livres WHERE id_livre=?", (id_livre,))
    conn.commit()
    conn.close()

# -----------------------------------------------
# RECHERCHER UN LIVRE
# -----------------------------------------------
def rechercher_livre(mot_cle):
    conn = connexion()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM livres
        WHERE titre LIKE ? OR auteur LIKE ? OR id_livre=?
    """, (f"%{mot_cle}%", f"%{mot_cle}%", mot_cle))
    livres = cursor.fetchall()
    conn.close()
    return livres

# -----------------------------------------------
# REMPLIR LA BASE DE DONNEES AVEC LES 29 LIVRES
# -----------------------------------------------
def remplir_data():
    # Verifier si la base est deja remplie
    livres = afficher_livres()
    if len(livres) > 0:
        print(f"Base de donnees deja remplie avec {len(livres)} livres.")
        return

    # -----------------------------------------------
    # BEBE 0-2 ans
    # -----------------------------------------------
    ajouter_livre("أول كلماتي",                    "دار الكتاب العربي",      "Bebe 0-2 ans / Eveil / Arabe",       2016, 5)
    ajouter_livre("Mon Premier Livre de Couleurs",  "Roger Priddy",           "Bebe 0-2 ans / Eveil / Francais",    2015, 4)
    ajouter_livre("Baby Touch and Feel Animals",    "DK Publishers",          "Bebe 0-2 ans / Eveil / Anglais",     2014, 5)

    # -----------------------------------------------
    # 2-4 ans
    # -----------------------------------------------
    ajouter_livre("حكاية أرنوب الصغير",            "دار المعرفة",            "2-4 ans / Conte / Arabe",            2018, 4)
    ajouter_livre("Boucle d Or et les 3 Ours",      "Robert Southey",         "2-4 ans / Conte / Francais",         1837, 5)
    ajouter_livre("Goldilocks and the 3 Bears",     "Robert Southey",         "2-4 ans / Conte / Anglais",          1837, 4)
    ajouter_livre("أتعلم الألوان والأشكال",         "دار الفكر",              "2-4 ans / Montessori / Arabe",       2018, 3)
    ajouter_livre("Mes Lettres Montessori",         "Marie-Helene Place",     "2-4 ans / Montessori / Francais",    2019, 4)
    ajouter_livre("My Montessori Colors",           "Roberta Rocchi",         "2-4 ans / Montessori / Anglais",     2017, 3)

    # -----------------------------------------------
    # 4-8 ans
    # -----------------------------------------------
    ajouter_livre("قصة علاء الدين",                "تراث عربي",              "4-8 ans / Conte / Arabe",            1800, 5)
    ajouter_livre("حكايات جحا للأطفال",            "تراث عربي",              "4-8 ans / Conte / Arabe",            1900, 4)
    ajouter_livre("سندريلا",                        "شارل بيرو",              "4-8 ans / Conte / Arabe",            2010, 5)
    ajouter_livre("Le Petit Chaperon Rouge",        "Charles Perrault",       "4-8 ans / Conte / Francais",         1697, 4)
    ajouter_livre("Cendrillon",                     "Charles Perrault",       "4-8 ans / Conte / Francais",         1697, 5)
    ajouter_livre("Pinocchio",                      "Carlo Collodi",          "4-8 ans / Conte / Francais",         1883, 3)
    ajouter_livre("The Little Mermaid",             "Hans Christian Andersen","4-8 ans / Conte / Anglais",          1837, 4)
    ajouter_livre("Snow White",                     "Brothers Grimm",         "4-8 ans / Conte / Anglais",          1812, 5)
    ajouter_livre("Apprends a Lire Montessori",     "Sylvie d Esclaibes",     "4-8 ans / Montessori / Francais",    2020, 4)
    ajouter_livre("تعلم القراءة مع مونتيسوري",     "دار الكتاب",             "4-8 ans / Montessori / Arabe",       2020, 3)
    ajouter_livre("Montessori Read and Write",      "Lynne Lawrence",         "4-8 ans / Montessori / Anglais",     2018, 4)

    # -----------------------------------------------
    # 8-12 ans
    # -----------------------------------------------
    ajouter_livre("ألف ليلة وليلة",               "تراث عربي",              "8-12 ans / Conte / Arabe",           1800, 4)
    ajouter_livre("علي بابا والأربعون لصاً",       "تراث عربي",              "8-12 ans / Conte / Arabe",           1800, 3)
    ajouter_livre("Le Petit Prince",               "Antoine de Saint-Exupery","8-12 ans / Conte / Francais",        1943, 5)
    ajouter_livre("Alice au Pays des Merveilles",  "Lewis Carroll",           "8-12 ans / Conte / Francais",        1865, 4)
    ajouter_livre("Harry Potter T1",               "J.K. Rowling",            "8-12 ans / Aventure / Anglais",      1997, 5)
    ajouter_livre("The Lion Witch and Wardrobe",   "C.S. Lewis",              "8-12 ans / Aventure / Anglais",      1950, 3)
    ajouter_livre("Montessori Histoire du Monde",  "Charlotte Poussin",       "8-12 ans / Montessori / Francais",   2019, 4)
    ajouter_livre("تاريخ العالم مع مونتيسوري",    "دار الفكر",              "8-12 ans / Montessori / Arabe",      2019, 3)
    ajouter_livre("Montessori History World",      "Susan Stephenson",        "8-12 ans / Montessori / Anglais",    2018, 2)

    print("✅ 29 livres ajoutes avec succes !")

# -----------------------------------------------
# TEST
# -----------------------------------------------
if __name__ == "__main__":
    creer_table()
    remplir_data()
    livres = afficher_livres()
    print(f"\n📚 Total : {len(livres)} livres dans la bibliotheque !")
    print("-" * 70)
    for livre in livres:
        print(f"ID: {livre[0]} | {livre[1]} | {livre[2]} | {livre[3]}")
    print("-" * 70)