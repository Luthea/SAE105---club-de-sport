from lire_le_fichier import donees
import matplotlib.pyplot as plt

COL_NAISSANCE = 4
COL_GENRE = 3

def categories(age):
        if age  < 7:
                return 'Mini Tennis'
        elif age < 18:
            return 'Jeunes'
        else:
            return 'Adultes'

effectif = {
    'Mini Tennis':  {'Madame' : 0, 'Monsieur' : 0},
    'Jeunes':        {'Madame' : 0, 'Monsieur' : 0},
    'Adultes':      {'Madame' : 0, 'Monsieur' : 0},
}

for ligne in donees:
        naissance = ligne[COL_NAISSANCE]
        genre = ligne[COL_GENRE]
        if naissance is not None and genre is not None:
              age = 2022 - naissance.year
              cat = categories(age)
              effectif[cat][genre] += 1
print(effectif)

fig, axes = plt.subplots(1, 3, figsize=(14, 5)) 
fig.suptitle('Répartition femmes / hommes par catégorie')

colors = ['hotpink', 'royalblue']

for ax, cat in zip(axes, effectif):
    labels = list(effectif[cat].keys())  
    valeurs = list(effectif[cat].values())
    total = sum(valeurs)

    ax.pie(valeurs, labels=labels, colors=colors,
           autopct='%1.1f%%', shadow=True, startangle=90)
    ax.set_title(f'{cat} ({total} adhérents)')

plt.tight_layout()
plt.savefig('Repartition-genre-categorie.png')
plt.show()

