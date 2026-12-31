from lire_le_fichier import donees
import matplotlib.pyplot as plt

#Numero des colonnes utiles
COL_GENRE = 3
COL_NAISSANCE = 4

#dictionnaire qui compte, pour chaque age, le nombre de femmes et d'hommes
#exemple : effectif[12] = {'Madame': 3, 'Monsieur': 8}
effectif = {}

#On parcourt les lignes du fichier
for ligne in donees:
    naissance = ligne[COL_NAISSANCE]
    genre = ligne[COL_GENRE]
    if naissance is not None and genre is not None:
        age = 2023 - naissance.year
        #si cet age n'est pas encore dans le dictionnaire, on le cree a 0
        if age not in effectif:
            effectif[age] = {'Madame': 0, 'Monsieur': 0}
        effectif[age][genre] += 1
print(effectif)

#On met les ages dans l'ordre, du plus jeune au plus vieux
ages = sorted(effectif.keys())
femmes = [effectif[a]['Madame'] for a in ages]
hommes = [effectif[a]['Monsieur'] for a in ages]

#Creation de l'histogramme cumule
fig, axes = plt.subplots(figsize=(14, 5))
axes.set_xlabel('Age')
axes.set_ylabel("Nombre d'adhérents")
axes.set_title('Histogramme cumulé par âge')

#les barres des hommes partent de 0
axes.bar(ages, hommes, 1.0, label='Hommes', color='royalblue', edgecolor='black')
#les barres des femmes partent du haut des barres des hommes (bottom=hommes)
axes.bar(ages, femmes, 1.0, bottom=hommes, label='Femmes', color='hotpink', edgecolor='black')

axes.legend()
plt.tight_layout()
plt.savefig('Histogramme-age.png')
plt.close()