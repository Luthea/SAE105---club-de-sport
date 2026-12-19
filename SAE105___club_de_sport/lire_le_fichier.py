import openpyxl
from pathlib import Path


#------------------------------------
# Lecture du fichier excel
#------------------------------------
DOSSIER = Path(__file__).parent
FICHIER = DOSSIER.parent / 'data' / 'Tableau.xlsx'
workbook = openpyxl.load_workbook(FICHIER, data_only=True)
titres_onglets = workbook.sheetnames
onglet1 = workbook[titres_onglets[0]]
#Liste des lignes
lignes = []
for row in onglet1.values:
    #ajoute de la ligne row à la liste lignes
    lignes.append(list(row))

COL_NAISSANCE = 4

colonnes = []
for column in onglet1.columns:
    colonnes.append([cell.value for cell in column])

#Fonction pour retirer les lignes vides 
donees = []
for ligne in lignes[2:]:
    if any(v is not None for v in ligne):
        donees.append(ligne)

#ferme le fichier excel
workbook.close()
