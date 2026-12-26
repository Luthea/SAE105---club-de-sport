from repartition_classement import ORDRE, COL_DERNIER, COL_MEILLEUR, compter
import matplotlib.pyplot as plt

effectif_dernier = compter(COL_DERNIER)
effectif_meilleur = compter(COL_MEILLEUR)


def tracer_histogramme(effectif, titre, nom_fichier):
    fig, axes = plt.subplots(figsize=(12, 5))
    axes.set_xlabel('Classement')
    axes.set_ylabel("Nombre d'adhérents")
    axes.set_title(titre)

    x = [c for c in ORDRE if c in effectif]
    histogramme = [effectif[c] for c in x]

    axes.bar(x, histogramme, 1.0, align='center', color='b', edgecolor='black')
    axes.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    plt.savefig(nom_fichier)
    plt.close()

print(effectif_dernier)
tracer_histogramme(effectif_dernier, 'Histogramme du dernier classement', 'Histo-dernier.png')
tracer_histogramme(effectif_meilleur, 'Histogramme du meilleur classement', 'Histo-meilleur.png')
