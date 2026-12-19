from lire_le_fichier import donees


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
    'Jeune':        {'Madame' : 0, 'Monsieur' : 0},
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
        