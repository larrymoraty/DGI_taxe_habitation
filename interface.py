# interface.py
# Interface graphique pour le calcul de la taxe d'habitation

import tkinter as tk
from tkinter import messagebox
from calculs import calculer_taxe

# ==== Infos de présentation (à personnaliser) ====
ETABLISSEMENT = "INSTITUT AFRICAIN D'INFORMATIQUE (IAI)"
ETUDIANT = "MBIMBI Larry"
ENSEIGNANT = " Saly NZOGHE "
SUJET = "Calcul de la taxe d'habitation - DGI Gabon"
ANNEE_SCOLAIRE = "2025-2026"


def calculer():
    try:
        nom = entry_nom.get()
        quartier = quartier_var.get().lower()
        logement = logement_var.get().lower()
        superficie = float(entry_superficie.get())

        if superficie <= 0:
            messagebox.showerror("Erreur", "La superficie doit être positive")
            return

        resultat = calculer_taxe(superficie, quartier, logement)

        recu = f"""
=== RECU DE TAXE D'HABITATION - DGI GABON ===

Contribuable : {nom}
Quartier     : {quartier}
Type         : {logement}
Superficie   : {superficie} m2

---------------------------------------------

Montant brut   : {resultat['montant_brut']:,.0f} FCFA
Abattement     : -{resultat['abattement']:,.0f} FCFA
Majoration     : +{resultat['majoration']:,.0f} FCFA

=== TOTAL DU : {resultat['montant_net']:,.0f} FCFA ===
"""

        zone_resultat.delete("1.0", tk.END)
        zone_resultat.insert(tk.END, recu)

    except ValueError:
        messagebox.showerror("Erreur", "Veuillez entrer une superficie valide")


# création de la fenêtre
fenetre = tk.Tk()
fenetre.title("Taxe d'habitation - DGI Gabon")
fenetre.geometry("900x700")
fenetre.minsize(700, 650)
fenetre.resizable(True, True)

# ==== En-tête / présentation ====
header = tk.Frame(fenetre, padx=30, pady=25)
header.pack(fill="x")

tk.Label(header, text="Calculatrice de taxe d'habitation", font=("Helvetica", 18, "bold")).pack()

tk.Label(
    header,
    text=f"Établissement : {ETABLISSEMENT}    |    Sujet : {SUJET}    |    Année : {ANNEE_SCOLAIRE}",
    font=("Cambria", 10, "bold"),
    fg="#440ae2",
).pack(pady=(0, 10))

tk.Label(
    header,
    text=f"Étudiant : {ETUDIANT}    |    Enseignant : {ENSEIGNANT}",
    font=("Cambria", 10, "bold"),
    fg="#440ae2",
).pack(pady=(4, 0))



separator = tk.Frame(fenetre, height=2, bd=1, relief="sunken")
separator.pack(fill="x", padx=10, pady=(0, 10))

# champs formulaire
tk.Label(fenetre, text="Nom du contribuable", anchor="w").pack(anchor="w", padx=10)
entry_nom = tk.Entry(fenetre, width=60, font=("Cambria", 12))
entry_nom.pack(padx=10, pady=4)

tk.Label(fenetre, text="Quartier", anchor="w").pack(anchor="w", padx=10)
quartier_var = tk.StringVar(fenetre)
quartier_var.set("")  # valeur par défaut
options_quartier = ["okala", "louis", "nzeng-ayong", "pk5", "centre-ville", "autres quartiers"]
quartier_menu = tk.OptionMenu(fenetre, quartier_var, *options_quartier)
quartier_menu.config(width=57, font=("Cambria", 12))
quartier_menu.pack(padx=10, pady=4)

tk.Label(fenetre, text="Type de logement", anchor="w").pack(anchor="w", padx=10)
logement_var = tk.StringVar(fenetre)
logement_var.set("")  # valeur par défaut
options_logement = ["villa", "appartement", "studio", "maison traditionnelle"]
logement_menu = tk.OptionMenu(fenetre, logement_var, *options_logement)
logement_menu.config(width=57, font=("Cambria", 12))
logement_menu.pack(padx=10, pady=4)

tk.Label(fenetre, text="Superficie (m2)", anchor="w").pack(anchor="w", padx=10)
entry_superficie = tk.Entry(fenetre, width=60, font=("Cambria", 12))
entry_superficie.pack(padx=10, pady=4)

# bouton calcul
tk.Button(fenetre, text="Calculer la taxe", command=calculer, width=22, font=("Cambria", 12, "bold")).pack(pady=14)

# zone d'affichage du résultat
zone_resultat = tk.Text(
    fenetre,
    height=18,
    width=90,
    wrap="word",
    bd=2,
    relief="groove",
    font=("Courier", 11),
)
zone_resultat.pack(padx=10, pady=(0, 10), expand=True, fill="both")

fenetre.mainloop()