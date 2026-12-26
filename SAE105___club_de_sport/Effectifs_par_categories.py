from lire_le_fichier import donees, lignes
import matplotlib.pyplot as plt

#Numero de la colonne de l'annee de naissance
COL_NAISSANCE = 4

#fonction qui donne la categorie d'une personne a partir de son age
def categories(age):
    if age < 7:
        return 'Mini Tennis'
    elif age < 18:
        return 'Jeunes'
    else:
        return 'Adultes'

#dictionnaire qui compte le nombre de personnes dans chaque categorie
effectif = {'Mini Tennis': 0, 'Jeunes': 0, 'Adultes': 0}

#On parcourt les lignes du fichier 
for ligne in donees:
    valeur = ligne[COL_NAISSANCE]
    if valeur is not None:
        annee = valeur.year
        age = 2023 - annee
        effectif[categories(age)] += 1
print(effectif)

#Creation du camembert
fig, axes = plt.subplots() 
axes.set_title('Effectifs par categories')

labels = list(effectif.keys())
nb_etudiants = list(effectif.values())
colors = ['blue', 'red', 'yellowgreen']
relief = True

plt.pie(nb_etudiants, colors=colors, autopct='%1.1f%%', shadow=relief, startangle=90)
axes.legend(labels, loc='center left', bbox_to_anchor=(1, 0.5))
plt.tight_layout()
axes.legend(loc='best')

plt.savefig('Effectifs_par_categories.png')
plt.close()