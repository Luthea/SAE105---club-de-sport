from lire_le_fichier import donees, lignes
from effectifs_annee import compter
import matplotlib.pyplot as plt

COL_COMMUNE = 11  

effectif = compter(COL_COMMUNE)
#regroupe les communes avec moins de 5 membres dans la categorie "Autres"
regroupe = {}
autres = 0
for commune in effectif:
    if effectif[commune] >= 5:
        regroupe[commune] = effectif[commune]
    else:
        autres += effectif[commune]
regroupe['Autres'] = autres
print(regroupe)

#creation du camembert
fig, axes = plt.subplots(figsize = (10, 6))
axes.set_title('Repartition par communes')

labels = []
nb_etudiants = []
for commune in regroupe:
    labels.append(commune + ' (' + str(regroupe[commune]) + ')')
    nb_etudiants.append(regroupe[commune])

#couleurs a utiliser pour la representation graphique
colors = ['blue', 'red', 'yellowgreen', 'gold', 'lightskyblue', 'lightcoral',
          'orange', 'purple', 'pink', 'gray']

plt.pie(nb_etudiants, colors=colors,
    autopct='%1.1f%%', shadow=False, startangle=90)

#position de la legende
axes.legend(labels, loc='center left', bbox_to_anchor=(1, 0.5))

#On enregistre le graphique dans un fichier png et on l'affiche
plt.tight_layout()
plt.savefig('Repartition-par-communes.png')
plt.close()