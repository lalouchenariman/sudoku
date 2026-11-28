# -*- coding: utf-8 -*-



#%% 
"""
Greedy Algorithm 

"""

def coloration_greedy(matrice_adjacence):
    nb_sommets = len(matrice_adjacence)
    couleurs = [-1] * nb_sommets  # Initialisation des couleurs, -1 signifie aucune couleur attribuée

    def couleur_disponible(sommet, couleur):
        for voisin in range(nb_sommets):
            if matrice_adjacence[sommet][voisin] == 1 and couleurs[voisin] == couleur:
                return False
        return True

    def attribuer_couleur(sommet):
        for couleur in range(nb_sommets):
            if couleur_disponible(sommet, couleur):
                return couleur

    for sommet in range(nb_sommets):
        couleurs[sommet] = attribuer_couleur(sommet)

    return couleurs


def afficher_couleurs(couleurs):
    for i, couleur in enumerate(couleurs):
        print(f"Couleur attribuée au sommet {i+1} : {couleur}")


# Exemple d'utilisation
matrice_adjacence_exemple =  [[ 0, 1, 1, 0, 1, 0],
	 [ 1, 0, 1, 1, 0, 1],
	 [ 1, 1, 0, 1, 1, 0],
	 [ 0, 1, 1, 0, 0, 1],
	 [ 1, 0, 1, 0, 0, 1],
	 [ 0, 1, 0, 1, 1, 0]]
   


resultat_coloration = coloration_greedy(matrice_adjacence_exemple)
afficher_couleurs(resultat_coloration)
#%% 
"""
 Welsh-Powell

"""


def coloration_welsh_powell(matrice_adjacence):
    nb_sommets = len(matrice_adjacence)
    degres = [sum(matrice_adjacence[i]) for i in range(nb_sommets)]  # Calcul des degrés des sommets

    # Tri des sommets en ordre décroissant de degrés
    sommets_tries = sorted(range(nb_sommets), key=lambda x: degres[x], reverse=True)

    couleurs = [-1] * nb_sommets  # Initialisation des couleurs, -1 signifie aucune couleur attribuée
    couleur_actuelle = 0


    for sommet in sommets_tries:
        #attribuer une couleur aux sommets non coloriés
        if couleurs[sommet] == -1:
            couleurs[sommet] = couleur_actuelle
            #attribuer la meme couleur aux sommets non adjacents 
            for not_voisin in range(nb_sommets):
                if matrice_adjacence[sommet][not_voisin] != 1 and couleurs[not_voisin] == -1:
                    couleurs[not_voisin] = couleur_actuelle
            couleur_actuelle += 1

    return couleurs

def afficher_couleurs(couleurs):
    for i, couleur in enumerate(couleurs):
        print(f"Couleur attribuée au sommet {i+1} : {couleur}")

# Exemple d'utilisation
matrice_adjacence_exemple = [[ 0, 1, 1, 0, 1, 0],
	 [ 1, 0, 1, 1, 0, 1],
	 [ 1, 1, 0, 1, 1, 0],
	 [ 0, 1, 1, 0, 0, 1],
	 [ 1, 0, 1, 0, 0, 1],
	 [ 0, 1, 0, 1, 1, 0]]

resultat_coloration_wp = coloration_welsh_powell(matrice_adjacence_exemple)
afficher_couleurs(resultat_coloration_wp)
#%% 

"""
 backtracking

"""
def coloration_backtracking(graph, nombre_couleurs):
    def est_couleur_valide(sommet, couleur):
        for voisin in range(len(graph)):
            if graph[sommet][voisin] and couleurs[voisin] == couleur:
                return False
        return True

    def colorer_sommets(sommet):
        if sommet == len(graph):
            return True  # Tous les sommets sont colorés

        for couleur in range(nombre_couleurs):
            if est_couleur_valide(sommet, couleur):
                couleurs[sommet] = couleur

                # Récursivement colorer les sommets suivants
                if colorer_sommets(sommet + 1):
                    return True

                # Si l'attribution de couleur ne mène pas à une solution, backtrack
                couleurs[sommet] = -1

        return False  # Aucune couleur valide n'a été trouvée

    couleurs = [-1] * len(graph)
    if colorer_sommets(0):
        return couleurs
    else:
        return None  # Aucune solution trouvée

# Exemple d'utilisation
graph_matrix =  graph = [
        [0, 1, 1, 1],
        [1, 0, 1, 0],
        [1, 1, 0, 1],
        [1, 0, 1, 0],
    ]
nombre_couleurs_utilisees = 3

resultat_coloration_backtracking = coloration_backtracking(graph_matrix, nombre_couleurs_utilisees)

if resultat_coloration_backtracking is not None:
    print("Coloration possible avec les couleurs :", resultat_coloration_backtracking)
else:
    print("Aucune coloration possible avec le nombre de couleurs spécifié.")
