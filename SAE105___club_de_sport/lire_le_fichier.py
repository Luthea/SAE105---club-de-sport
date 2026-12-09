import openpyxl


#------------------------------------
# Lecture du fichier excel
#------------------------------------



workbook = openpyxl.load_workbook('C:/Users/Carameea/Documents/SAE105---club-de-sport/data/Tableau.xlsx', data_only = True)
titres_onglets = workbook.sheetnames
onglet1 = workbook[titres_onglets[0]]
#Liste des lignes
lignes = []
for row in onglet1.values:
    #ajoute de la ligne row à la liste lignes
    lignes.append(list(row))


colonnes = []
for column in onglet1.columns:
    colonnes.append([cell.value for cell in column])

#Fonction pour retirer les lignes vides 
donees = []
for ligne in lignes[1:]:
    if any(v is not None for v in ligne):
        donees.append(ligne)

#------------------------------------
#Fonction pour les effectifs de l'aneee
#------------------------------------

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
#La fonction qui montre les effectifs de l'année
print("Effectifs de l'année :", len(donees))
#------------------------------------
  







#ferme le fichier excel
workbook.close()