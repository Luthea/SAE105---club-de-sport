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
              age = 2023 - naissance.year
              cat = categories(age)
              effectif[cat][genre] += 1
print(effectif)

cats = list(effectif.keys())
femmes = [effectif[c]['Madame'] for c in cats]
hommes = [effectif[c]['Monsieur'] for c in cats]
x = range(len(cats))

fig, axes = plt.subplots(figsize=(9, 5))
axes.bar([i - 0.2 for i in x], femmes, 0.4, label='Femmes', color='hotpink')
axes.bar([i + 0.2 for i in x], hommes, 0.4, label='Hommes', color='royalblue')
axes.set_xticks(list(x))
axes.set_xticklabels(cats)
axes.set_ylabel("Nombre d'adhérents")
axes.set_title('Répartition femmes / hommes par catégorie')
axes.legend()
plt.tight_layout()
plt.savefig('Repartition-genre-categorie.png')
plt.close()

