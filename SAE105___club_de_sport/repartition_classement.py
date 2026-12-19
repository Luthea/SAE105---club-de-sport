from lire_le_fichier import donees, lignes
import openpyxl

entetes = lignes[1]

COL_DERNIER = entetes.index('Dernier class. tennis')
COL_MEILLEUR = entetes.index('Meilleur class. tennis')

ORDRE = ['NC', 'ND', '40', '30/5', '30/4', '30/3', '30/2', '30/1', '30',
         '15/5', '15/4', '15/3', '15/2', '15/1', '15',
         '5/6', '4/6', '3/6', '2/6', '1/6', '0',
         '-2/6', '-4/6', '-15', '-30']

def compter(num_colonne):
    effectif = {}
    for ligne in donees:
        valeur = ligne[num_colonne]
        if valeur is not None:
            valeur = str(valeur).strip()
            if valeur in effectif:
                effectif[valeur] += 1
            else:
                effectif[valeur] = 1
    return effectif

dernier = compter(COL_DERNIER)
meilleur = compter(COL_MEILLEUR)
