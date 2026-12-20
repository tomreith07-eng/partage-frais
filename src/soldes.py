"""Comparer les avances aux parts dues et proposer des remboursements."""

from partage import repartir


def bilan(avances):
    """Renvoie pour chaque personne le couple (part, solde), en centimes."""
    if not avances or any(type(v) is not int or v < 0 for v in avances.values()):
        raise ValueError("Il faut des avances entières positives ou nulles.")
    parts = repartir(sum(avances.values()), len(avances))
    return {nom: (part, avances[nom] - part) for nom, part in zip(avances, parts)}


def remboursements(comptes):
    """Un virement solde au moins une des deux personnes concernées."""
    debiteurs = []
    crediteurs = []
    for nom, (_, solde) in comptes.items():
        if solde < 0:
            debiteurs.append([nom, -solde])
        elif solde > 0:
            crediteurs.append([nom, solde])

    virements = []
    i = j = 0
    while i < len(debiteurs) and j < len(crediteurs):
        payeur, dette = debiteurs[i]
        destinataire, credit = crediteurs[j]
        montant = min(dette, credit)
        virements.append((payeur, destinataire, montant))
        debiteurs[i][1] -= montant
        crediteurs[j][1] -= montant
        if debiteurs[i][1] == 0:
            i += 1
        if crediteurs[j][1] == 0:
            j += 1

    if i != len(debiteurs) or j != len(crediteurs):
        raise ValueError("Les soldes ne se compensent pas.")
    return virements
