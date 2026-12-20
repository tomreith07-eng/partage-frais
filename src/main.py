"""Lancement : python src/main.py Alice=48,50 Bilal=19,90 Chloé=10"""

import sys

from partage import afficher, centimes
from soldes import bilan, remboursements

EXEMPLE = ["Alice=48,50", "Bilal=19,90", "Chloé=10"]


def lire_avances(entrees):
    if not 2 <= len(entrees) <= 100:
        raise ValueError("Indiquez entre 2 et 100 participants.")
    avances = {}
    deja_vus = set()
    for entree in entrees:
        nom, sep, montant = entree.partition("=")
        nom = nom.strip()
        if not sep or not nom or not nom.isprintable():
            raise ValueError("Utilisez le format Prénom=montant.")
        if nom.casefold() in deja_vus:
            raise ValueError(f"Nom en double : {nom}. Regroupez ses avances.")
        avances[nom] = centimes(montant)
        deja_vus.add(nom.casefold())
    return avances


def resultat(avances):
    comptes = bilan(avances)
    largeur = max(10, max(len(nom) for nom in comptes))
    lignes = [f"Total partagé : {afficher(sum(avances.values()))}", "",
              f"{'Personne':<{largeur}} {'Avance':>14} {'Part':>14} {'Solde':>14}"]
    for nom, (part, solde) in comptes.items():
        lignes.append(f"{nom:<{largeur}} {afficher(avances[nom]):>14} "
                      f"{afficher(part):>14} {afficher(solde):>14}")
    lignes.append("")
    virements = remboursements(comptes)
    if not virements:
        lignes.append("Les comptes sont déjà équilibrés.")
    for payeur, destinataire, montant in virements:
        lignes.append(f"{payeur} verse {afficher(montant)} à {destinataire}.")
    return "\n".join(lignes)


def main(args):
    if args in (["-h"], ["--help"]):
        print("Usage : python src/main.py Prénom=montant Prénom=montant ...")
        print("Sans argument, le programme affiche un exemple à trois.")
        return 0
    try:
        if not args:
            print("Exemple : " + " ".join(EXEMPLE))
        print(resultat(lire_avances(args or EXEMPLE)))
        return 0
    except ValueError as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
