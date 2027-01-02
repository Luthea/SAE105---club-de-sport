
# Compte les femmes et les hommes dans chaque catégorie d'âge
# (Mini Tennis, Jeunes, Adultes) et trace le résultat en barres côte à côte.
 
from lire_le_fichier import donees
import matplotlib.pyplot as plt
 
# Numéros des colonnes dans le fichier Excel (vu qu'on compte à partir de 0)
COL_NAISSANCE = 4
COL_GENRE = 3
 
# Donne la catégorie d'un adhérent à partir de son âge.
# Moins de 7 an : Mini Tennis / de 7 à 17 ans : Jeunes / 18 ans et plus : Adltes
def categories(age):
        if age  < 7:
                return 'Mini Tennis'
        # Ici l'age est forcément >= 7, sinon on serait déjà sorti avec le return
        elif age < 18:
            return 'Jeunes'
        else:
            return 'Adultes'
 
# Dictionnaire de dictionnaire, pour chaque catégorie, un compteur par genre
# Ex : effectif['Jeunes']['Madame'] = nombre de filles chez les Jeunes
effectif = {
    'Mini Tennis':  {'Madame' : 0, 'Monsieur' : 0},
    'Jeunes':        {'Madame' : 0, 'Monsieur' : 0},
    'Adultes':      {'Madame' : 0, 'Monsieur' : 0},
}
 
for ligne in donees:
        naissance = ligne[COL_NAISSANCE]
        genre = ligne[COL_GENRE]
        # On ignore les adhérents dont la date de naissance ou le genre est vide
        if naissance is not None and genre is not None:
              # naissance est une date : .year en extrait l'année.
              # C'est l'âge atteint dans l'année 2023, sans tenir compte du mois ni du jour
              age = 2023 - naissance.year
              cat = categories(age)
              # On ajoute 1 au compteur de la bonne catégorie et du bon genre
              effectif[cat][genre] += 1
print(effectif)
 
# Préparation des données du graphique
cats = list(effectif.keys())                        # noms des 3 catégories
femmes = [effectif[c]['Madame'] for c in cats]      # nombre de femmes par catégorie
hommes = [effectif[c]['Monsieur'] for c in cats]    # nombre d'hommes par catégorie
x = range(len(cats))                                # positions 0, 1, 2 sur l'axe

fig, axes = plt.subplots(figsize=(9, 5))
# Chaque barre a une largeur de 0.4, On décale les femmes de 0.2 vers la gauche et
# les hommes de 0.2 vers la droite, les deux barres sont côte à côte
axes.bar([i - 0.2 for i in x], femmes, 0.4, label='Femmes', color='hotpink')
axes.bar([i + 0.2 for i in x], hommes, 0.4, label='Hommes', color='royalblue')
# Remplace les positions 0, 1, 2 par les noms des catégorie
axes.set_xticks(list(x))
axes.set_xticklabels(cats)
axes.set_ylabel("Nombre d'adhérents")
axes.set_title('Répartition femmes / hommes par catégorie')
# Affiche la légende à partir des label donnés plus haut
axes.legend()
# Ajuste les marges, enregistre l'image, puis ferme la figure
plt.tight_layout()
plt.savefig('Repartition-genre-categorie.png')
plt.close()