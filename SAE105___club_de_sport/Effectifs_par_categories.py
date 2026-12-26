from lire_le_fichier import donees, lignes
import matplotlib.pyplot as plt

COL_NAISSANCE = 4

def categories(age):
    if age < 7:
        return 'Mini Tennis'
    elif age < 18:
        return 'Jeunes'
    else:
        return 'Adultes'

effectif = {'Mini Tennis': 0, 'Jeunes': 0, 'Adultes': 0}

for ligne in donees:
    valeur = ligne[COL_NAISSANCE]
    if valeur is not None:
        annee = valeur.year
        age = 2023 - annee
        effectif[categories(age)] += 1
print(effectif)

fig, axes = plt.subplots()  # Creation d'une figure avec un seul axe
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