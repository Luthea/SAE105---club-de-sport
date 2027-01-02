import sys
sys.path.append('../SAE105___club_de_sport')

from Effectifs_par_categories import categories

print(categories(5))    # doit afficher Mini Tennis
print(categories(10))   # doit afficher Jeunes
print(categories(30))   # doit afficher Adultes