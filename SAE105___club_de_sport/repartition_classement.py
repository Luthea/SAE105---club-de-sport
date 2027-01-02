# Compte combien d'adhérents du club ont chaque classement de tennis
# (pour le dernier classement et pour le meilleur classement).

# donees : les lignes des adhérents / lignes : toutes les lignes du fichier Excel
from lire_le_fichier import donees, lignes
import openpyxl

# Les titres des colonnes sont sur la 2e ligne du fichier (indice 1 vu qu'on compte à partir de 0)
entetes = lignes[1]

# index() donne la position d'un titre dans la liste : on retrouve donc
# le numéro de la colonne sans avoir à le compter à la main
COL_DERNIER = entetes.index('Dernier class. tennis')
COL_MEILLEUR = entetes.index('Meilleur class. tennis')

# Classements du plus faible au plus fort.
# Cette liste sert à afficher les barres dans le bon ordre sur les histogrammes :
# tri alphabétique ne marcherait pas ('15' passerait avant '30/5', par exemple).
ORDRE = ['NC', 'ND', '40', '30/5', '30/4', '30/3', '30/2', '30/1', '30',
         '15/5', '15/4', '15/3', '15/2', '15/1', '15',
         '5/6', '4/6', '3/6', '2/6', '1/6', '0',
         '-2/6', '-4/6', '-15', '-30']

# Compte le nombre d'adhérents pour chaque valeur d'une colonne.
# Paramètre : num_colonne, le numéro de la colonne à étudier
# Renvoie   : un dictionnaire {classement: nombre d'adhérents}, ex. {'NC': 12, '30/1': 5}
def compter(num_colonne):
    effectif = {}
    for ligne in donees:
        valeur = ligne[num_colonne]
        # None = case vide dans le fichier Excel : on l'ignore
        if valeur is not None:
            # str() : Excel peut donner le nombre 30 au lieu du texte '30'
            # strip() : enlève les espaces au début et à la fin
            valeur = str(valeur).strip()
            if valeur in effectif:
                # Classement déjà rencontré : on ajoute 1
                effectif[valeur] += 1
            else:
                # Première fois qu'on voit ce classement : on le crée avec 1
                effectif[valeur] = 1
    return effectif

dernier = compter(COL_DERNIER)
meilleur = compter(COL_MEILLEUR)
