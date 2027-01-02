# Trace les histogrammes du dernier et du meilleur classement des adhérents,
# et les enregistre sous forme d'images PNG.
from repartition_classement import ORDRE, COL_DERNIER, COL_MEILLEUR, compter
import matplotlib.pyplot as plt

# Dictionnaires {classement: nombre d'adhérents}
effectif_dernier = compter(COL_DERNIER)
effectif_meilleur = compter(COL_MEILLEUR)

# Paramètres : effectif, le dictionnaire {classement: nombre d'adhérents}

def tracer_histogramme(effectif, titre, nom_fichier):
    # fig = l'image entière, axes = la zone où on dessine ; figsize = taille en pouces
    fig, axes = plt.subplots(figsize=(12, 5))
    axes.set_xlabel('Classement')
    axes.set_ylabel("Nombre d'adhérents")
    axes.set_title(titre)

    # On parcourt ORDRE (et pas le dictionnaire) pour avoir les classements du plus
    # faible au plus fort, en gardant seulement ceux qu'au moins un adhérent possède
    x = [c for c in ORDRE if c in effectif]
    histogramme = [effectif[c] for c in x]

    # 1.0 = largeur des barres : elles se touchent, comme dans un histogramme
    axes.bar(x, histogramme, 1.0, align='center', color='b', edgecolor='black')
    # Incline les noms des classements pour qu'ils ne se chevauchent pas
    axes.tick_params(axis='x', rotation=45)
    # Ajuste les marges pour que rien ne soit coupé

    plt.tight_layout()
    plt.savefig(nom_fichier)
    plt.close()

print(effectif_dernier)
tracer_histogramme(effectif_dernier, 'Histogramme du dernier classement', 'Histo-dernier.png')
tracer_histogramme(effectif_meilleur, 'Histogramme du meilleur classement', 'Histo-meilleur.png')
