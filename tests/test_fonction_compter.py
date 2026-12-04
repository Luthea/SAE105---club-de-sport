import openpyxl

workbook = openpyxl.load_workbook('C:/Users/Carameea/Documents/SAE105---club-de-sport/data/fichier-excel-club-de-sport.xlsx', data_only = True)
titres_onglets = workbook.sheetnames
onglet1 = workbook[titres_onglets[0]]

lignes = []
for row in onglet1.values:
    #ajoute de la ligne row à la liste lignes
    lignes.append(list(row))


donees = []
for ligne in lignes[1:]:
    if any(v is not None for v in ligne):
        donees.append(ligne)




def compter(num_colonne):
    effectif = {}
    for ligne in donees:
        if valeur is not None:
            if valeur in effectif:
                effectif[valeur] += 1
            else:
                effectif[valeur] = 1
    return effectif

print("Effectifs de l'année :", len(donees))


















workbook.close()