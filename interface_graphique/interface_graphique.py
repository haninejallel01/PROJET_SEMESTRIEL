# interface_graphique.py
# Bibliotheque pour enfants
# 2026

import tkinter as tk
from tkinter import ttk, messagebox
import sys, os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gestionnaire.gestionnaire import initialiser, ajouter, afficher, modifier, supprimer, rechercher

initialiser()

# fenetre
fenetre = tk.Tk()
fenetre.title("Bibliotheque")
fenetre.geometry("1100x650")
fenetre.config(bg="white")

# titre
tk.Label(fenetre, text="Bibliotheque pour Enfants",
         font=("Arial", 16, "bold"),
         bg="#1E3A5F", fg="white",
         pady=10).pack(fill="x")

# corps
corps = tk.Frame(fenetre, bg="white")
corps.pack(fill="both", expand=True, padx=10, pady=10)

# panneau gauche
gauche = tk.LabelFrame(corps, text="Informations du livre",
                        font=("Arial", 10, "bold"),
                        bg="white", fg="#1E3A5F")
gauche.pack(side="left", fill="y", padx=(0, 10))

# champs
def champ(parent, label, ligne):
    tk.Label(parent, text=label, bg="white",
             font=("Arial", 9)).grid(row=ligne, column=0,
             sticky="w", padx=8, pady=4)
    c = tk.Entry(parent, width=22, font=("Arial", 10))
    c.grid(row=ligne, column=1, padx=8, pady=4)
    return c

champ_titre     = champ(gauche, "Titre :",     0)
champ_auteur    = champ(gauche, "Auteur :",    1)
champ_categorie = champ(gauche, "Categorie :", 2)
champ_annee     = champ(gauche, "Annee :",     3)
champ_quantite  = champ(gauche, "Quantite :",  4)

tk.Label(gauche, text="Statut :", bg="white",
         font=("Arial", 9)).grid(row=5, column=0, sticky="w", padx=8, pady=4)

champ_statut = ttk.Combobox(gauche, width=20,
                             values=["disponible", "emprunte", "reserve"])
champ_statut.grid(row=5, column=1, padx=8, pady=4)
champ_statut.set("disponible")

tk.Label(gauche, text="Rechercher :", bg="white",
         font=("Arial", 9)).grid(row=6, column=0, sticky="w", padx=8, pady=4)

champ_recherche = tk.Entry(gauche, width=22, font=("Arial", 10))
champ_recherche.grid(row=6, column=1, padx=8, pady=4)

# separateur
tk.Frame(gauche, bg="#E2E8F0", height=1).grid(row=7, column=0,
         columnspan=2, sticky="ew", padx=8, pady=5)

# boutons
cadre_btn = tk.Frame(gauche, bg="white")
cadre_btn.grid(row=8, column=0, columnspan=2, padx=8, pady=5)

def creer_btn(texte, couleur, cmd):
    tk.Button(cadre_btn, text=texte,
              bg=couleur, fg="white",
              font=("Arial", 10, "bold"),
              width=20, pady=5,
              relief="flat",
              cursor="hand2",
              command=cmd).pack(pady=3)

# panneau droit - tableau
droite = tk.LabelFrame(corps, text="Liste des Livres",
                        font=("Arial", 10, "bold"),
                        bg="white", fg="#1E3A5F")
droite.pack(side="left", fill="both", expand=True)

style = ttk.Style()
style.configure("Bib.Treeview",
    rowheight=28, font=("Arial", 10))
style.configure("Bib.Treeview.Heading",
    font=("Arial", 10, "bold"))

colonnes = ("id", "titre", "auteur", "categorie", "annee", "quantite", "statut")
tableau = ttk.Treeview(droite, columns=colonnes,
                        show="headings", style="Bib.Treeview")

tableau.column("id",        width=40,  anchor="center")
tableau.column("titre",     width=200, anchor="w")
tableau.column("auteur",    width=150, anchor="w")
tableau.column("categorie", width=180, anchor="w")
tableau.column("annee",     width=60,  anchor="center")
tableau.column("quantite",  width=55,  anchor="center")
tableau.column("statut",    width=90,  anchor="center")

for col in colonnes:
    tableau.heading(col, text=col.capitalize())

scrollbar = ttk.Scrollbar(droite, orient="vertical", command=tableau.yview)
tableau.configure(yscrollcommand=scrollbar.set)
tableau.pack(side="left", fill="both", expand=True, padx=5, pady=5)
scrollbar.pack(side="right", fill="y")

# ============================================
# FONCTIONS
# ============================================
id_selectionne = None

def actualiser():
    for ligne in tableau.get_children():
        tableau.delete(ligne)
    liste = afficher()
    for livre in liste:
        tableau.insert("", "end", values=livre)

def vider_champs():
    global id_selectionne
    id_selectionne = None
    champ_titre.delete(0, tk.END)
    champ_auteur.delete(0, tk.END)
    champ_categorie.delete(0, tk.END)
    champ_annee.delete(0, tk.END)
    champ_quantite.delete(0, tk.END)
    champ_statut.set("disponible")
    champ_recherche.delete(0, tk.END)

def selectionner(event):
    global id_selectionne
    selection = tableau.selection()
    if selection:
        ligne = tableau.item(selection[0])["values"]
        id_selectionne = ligne[0]
        champ_titre.delete(0, tk.END)
        champ_titre.insert(0, ligne[1])
        champ_auteur.delete(0, tk.END)
        champ_auteur.insert(0, ligne[2])
        champ_categorie.delete(0, tk.END)
        champ_categorie.insert(0, ligne[3])
        champ_annee.delete(0, tk.END)
        champ_annee.insert(0, ligne[4])
        champ_quantite.delete(0, tk.END)
        champ_quantite.insert(0, ligne[5])
        champ_statut.set(ligne[6])

def btn_ajouter():
    t  = champ_titre.get()
    a  = champ_auteur.get()
    c  = champ_categorie.get()
    an = champ_annee.get()
    q  = champ_quantite.get()
    succes, msg = ajouter(t, a, c, an, q)
    messagebox.showinfo("Bibliotheque", msg)
    if succes:
        vider_champs()
        actualiser()

def btn_modifier():
    if id_selectionne is None:
        messagebox.showwarning("Bibliotheque", "Selectionne un livre dabord !")
        return
    t  = champ_titre.get()
    a  = champ_auteur.get()
    c  = champ_categorie.get()
    an = champ_annee.get()
    q  = champ_quantite.get()
    s  = champ_statut.get()
    succes, msg = modifier(id_selectionne, t, a, c, an, q, s)
    messagebox.showinfo("Bibliotheque", msg)
    if succes:
        vider_champs()
        actualiser()

def btn_supprimer():
    if id_selectionne is None:
        messagebox.showwarning("Bibliotheque", "Selectionne un livre dabord !")
        return
    rep = messagebox.askyesno("Bibliotheque", "Confirmer la suppression ?")
    if rep:
        succes, msg = supprimer(id_selectionne)
        messagebox.showinfo("Bibliotheque", msg)
        vider_champs()
        actualiser()

def btn_rechercher():
    mot = champ_recherche.get()
    resultats = rechercher(mot)
    for ligne in tableau.get_children():
        tableau.delete(ligne)
    for livre in resultats:
        tableau.insert("", "end", values=livre)

def ouvrir_chatbot():
    from chatbot.chatbot import poser_question

    chat = tk.Toplevel(fenetre)
    chat.title("Chatbot")
    chat.geometry("480x420")
    chat.config(bg="white")

    tk.Label(chat, text="Chatbot - Assistant Bibliotheque",
             font=("Arial", 12, "bold"),
             bg="#1E3A5F", fg="white",
             pady=8).pack(fill="x")

    zone = tk.Text(chat, font=("Arial", 10),
                   bg="#F8FAFC", fg="#0F172A",
                   state="disabled", wrap="word")
    zone.pack(fill="both", expand=True, padx=10, pady=8)

    cadre = tk.Frame(chat, bg="white")
    cadre.pack(fill="x", padx=10, pady=(0, 10))

    champ_q = tk.Entry(cadre, font=("Arial", 10), width=35)
    champ_q.pack(side="left", padx=(0, 8), ipady=4)

    def envoyer():
        question = champ_q.get().strip()
        if question == "":
            return
        zone.config(state="normal")
        zone.insert("end", f"Vous : {question}\n")
        zone.config(state="disabled")
        champ_q.delete(0, tk.END)
        chat.update()

        reponse = poser_question(question)

        zone.config(state="normal")
        zone.insert("end", f"Assistant : {reponse}\n\n")
        zone.see("end")
        zone.config(state="disabled")

    tk.Button(cadre, text="Envoyer",
              bg="#1E3A5F", fg="white",
              font=("Arial", 10, "bold"),
              relief="flat", cursor="hand2",
              command=envoyer).pack(side="left")

    zone.config(state="normal")
    zone.insert("end", "Assistant : Bonjour ! Pose-moi des questions sur les livres.\n\n")
    zone.config(state="disabled")

    champ_q.bind("<Return>", lambda e: envoyer())

tableau.bind("<ButtonRelease-1>", selectionner)

creer_btn("Ajouter",    "#10B981", btn_ajouter)
creer_btn("Modifier",   "#3B82F6", btn_modifier)
creer_btn("Supprimer",  "#EF4444", btn_supprimer)
creer_btn("Rechercher", "#8B5CF6", btn_rechercher)
creer_btn("Actualiser", "#F59E0B", actualiser)
creer_btn("Chatbot",    "#1E3A5F", ouvrir_chatbot)

actualiser()
fenetre.mainloop()