from lire_le_fichier import donees, lignes

def compter(num_colonne):
    effectif = {}
    for ligne in donees:
        valeur = ligne[num_colonne]
        if valeur is not None:
            if valeur in effectif:
                effectif[valeur] += 1
            else:
                effectif[valeur] = 1
    return effectif

print("Effectif de l'année :", len(donees))
