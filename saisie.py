
# Ce module contient toutes les fonctions liées à la saisie et la validation des données utilisateur.

def saisir_nom():
    """Demande le nom du contribuable"""
    nom = input("Entrez le nom du contribuable : ")
    return nom


def saisir_quartier():
    """
    Demande le quartier et vérifie qu'il est valide.
    La comparaison est insensible à la casse.
    """
    quartiers_valides = ["okala", "louis", "nzeng-ayong", "pk5", "centre-ville"]

    while True:
        quartier = input("Entrez le quartier : ").lower()

        if quartier in quartiers_valides:
            return quartier
        else:
            print("Quartier invalide. Choisissez parmi : Okala, Louis, Nzeng-Ayong, PK5, Centre-Ville.")


def saisir_type_logement():
    """
    Demande le type de logement et vérifie qu'il est valide.
    """
    types_valides = ["villa", "appartement", "studio", "maison traditionnelle"]

    while True:
        logement = input("Type de logement (Villa, Appartement, Studio, Maison traditionnelle) : ").lower()

        if logement in types_valides:
            return logement
        else:
            print("Type de logement invalide.")


def saisir_superficie():
    """
    Demande la superficie et vérifie qu'elle est positive.
    """
    while True:
        try:
            superficie = float(input("Entrez la superficie en m² : "))

            if superficie > 0:
                return superficie
            else:
                print("La superficie doit être strictement positive.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")