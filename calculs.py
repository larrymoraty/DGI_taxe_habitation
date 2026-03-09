# calculs.py
# Ce module contient les fonctions permettant de calculer la taxe d'habitation.

def taux_quartier(quartier):
    """
    Retourne le taux par m2 selon le quartier.
    """
    if quartier in ["okala", "louis"]:
        return 2500
    elif quartier in ["nzeng-ayong", "pk5"]:
        return 800
    elif quartier == "centre-ville":
        return 3500
    else:
        return 1200


def abattement_logement(type_logement):
    """
    Retourne le taux d'abattement selon le type de logement.
    """
    abattements = {
        "villa": 0,
        "appartement": 0.15,
        "studio": 0.25,
        "maison traditionnelle": 0.40
    }

    return abattements[type_logement]


def calculer_taxe(superficie, quartier, logement):
    """
    Effectue toutes les étapes du calcul de la taxe.
    """

    # taux du quartier
    taux = taux_quartier(quartier)

    # calcul du montant brut
    montant_brut = taux * superficie

    # calcul de l'abattement
    taux_abattement = abattement_logement(logement)
    abattement = montant_brut * taux_abattement

    # montant après abattement
    montant_net = montant_brut - abattement

    # majoration si superficie > 200
    majoration = 0
    if superficie > 200:
        majoration = montant_net * 0.10
        montant_net += majoration

    # retour des résultats
    return {
        "taux": taux,
        "montant_brut": montant_brut,
        "taux_abattement": taux_abattement,
        "abattement": abattement,
        "majoration": majoration,
        "montant_net": montant_net
    }