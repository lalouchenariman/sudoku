#pour cree l interface graphique en python
from tkinter import *
from tkinter import messagebox
from solver import solver
import time

#cree notre fenetre
fenetre = Tk()

def centrer_fenetre(fenetre, largeur, hauteur):
    largeur_ecran = fenetre.winfo_screenwidth()
    hauteur_ecran = fenetre.winfo_screenheight()

    x_position = (largeur_ecran - largeur) // 2
    y_position = (hauteur_ecran - hauteur) // 2

    fenetre.geometry(f"{largeur}x{hauteur}+{x_position}+{y_position}")

def update_timer():
    elapsed_time = int(time.time() - start_time)
    minutes, seconds = divmod(elapsed_time, 60)
    timer_text = f"Temps écoulé: {minutes}:{seconds:02d}"
    timer_label.config(text=timer_text)
    fenetre.after(1000, update_timer)
    

cells = {}
"""
	verifier si ce que on a ecrit est un chiffre ou vide
"""
def Validate_Number(P):
    out = (P.isdigit() or P == "") and len(P) < 2
    return out
    
 
"""
 	La fonction Validate_Number est enregistrée sous le nom valide pour une utilisation ultérieure avec Tkinter. Cela signifie que valide peut être utilisé comme l'option validatecommand dans les widgets Entry pour spécifier la fonction de validation 
"""
valide = fenetre.register(Validate_Number)

"""
	crée une grille 3x3 de champs de saisie qui activent la validation lors de la saisie.ils appelent à chaque tentative de saisie "Validate_Number", passant le texte actuel comme argument.et on enregistre chaque champs dans un dictionnaire avec des clés basées sur les positions dans la grille.
"""
def draw3x3Grid(row, column, bgcolor):
    for i in range(3):
        for j in range(3):
            champs_de_saisie  = Entry(fenetre, width=5, bg=bgcolor, justify="center", validate="key", validatecommand=(valide, "%P"))
            champs_de_saisie.grid(row=row + i + 1, column=column + j + 1, sticky="nsew", padx=1, pady=1, ipady=5)
            cells[(row + i + 1, column + j + 1)] = champs_de_saisie 

"""
	crée une grille Sudoku complète de 9x9 elle utilise la méthode draw3x3Grid pour créer des sous-grilles de 3x3, et elle alterne les couleurs de fond entre deux teintes.
"""
def draw9x9Grid():
    color = "#E8F7F7"
    for row in range(1, 10, 3):
        for col in range(0, 9, 3):
            draw3x3Grid(row, col, color)
            if color == "#E8F7F7":
                color = "#C2CECE"
            else:
                color = "#E8F7F7"


solution = Label(fenetre, text="Bingo!", fg="green", bg="#E8F7F7")

"""
	effacer les valeurs dans les cellules de la grille en récupèrant la cellule la position (row, col) de chaque cellule et en supprimant le texte actuel.
	* la première ligne (ligne 1) et la première colonne (colonne 0) sont souvent utilisées pour d'autres éléments dans l'interface utilisateur du Sudoku, comme des étiquettes ou des indices, et non pour les cellules du Sudoku proprement dites.
	 *On commence à la deuxième ligne (ligne 2) et on va jusqu'à la onzième ligne (ligne 10). Cela donne un total de 9 lignes (de 2 à 10 inclus).
	 *On commence à la première colonne (colonne 1) et on va jusqu'à la dixième colonne (colonne 9). Cela donne un total de 9 colonnes.
"""
def clear_Values():
    solution.place_forget()  
    for row in range(2, 11):
        for col in range(1, 10):
            cell = cells[(row, col)]
            cell.delete(0, "end")


"""
	récupérer les valeurs actuellement présentes dans les cellules de la grille et les stocker dans une liste bidimensionnelle.
	*on récupère la valeur actuelle de la cellule (row, col)
	*Si la cellule n'est pas vide, ajoute cette valeur (convertie en entier) à la liste, cette derniere sera ajouter à liste principale
	
"""
def getValues():
    liste_valeurs = []
    solution.place_forget() 
    for row in range(2, 11):
        liste_valeurs_ligne = []
        for col in range(1, 10):
            val = cells[(row, col)].get()
            if val == "":
                liste_valeurs_ligne.append(0)
            else:
                liste_valeurs_ligne.append(int(val))
        liste_valeurs.append(liste_valeurs_ligne)
    
    update_Values(liste_valeurs)

"""
	mettre à jour les valeurs de la grille en fonction de la solution du Sudoku
	*Si une solution existe alors on supprime le contenu actuel de la cellule et on insère la valeur de la solution
	*sinon on affiche une boîte de dialogue d'erreur
	
"""

def update_Values(s):
    sol=solver(s)
    if sol!="no":
        for rows in range(2,11):
            for col in range(1,10):
                cells[(rows,col)].delete(0,"end")
                cells[(rows,col)].insert(0,sol[rows-2][col-1])
        solution.place(x=500, y=230) 
        
    else:
        messagebox.showerror(title="Erreur", message="Il n'existe pas de solution.")
        solution.place_forget() 

def fermer_fenetre():
    fenetre.destroy()
    
# Retire la barre de titre
#fenetre.overrideredirect(True) 
fenetre.title("SUDOKU")
fenetre.geometry("620x320") 
fenetre.resizable(height=False,width=False)
fenetre['bg']='#E8F7F7'
centrer_fenetre(fenetre, 620, 320)
draw9x9Grid()

label_sudoku = Label(fenetre, text="Sudoku 9X9", font=("Verdana", 18, "bold"), bg="#E8F7F7", fg="#AEB9B9")
label_sudoku.place(x=445, y=30)

resoudre = Button(fenetre, command=getValues, text="resoudre", width=10, bg="#C2CECE")
resoudre.place(x=470, y=75)

Clear = Button(fenetre, command=clear_Values, text="Clear", width=10 , bg="#C2CECE")
Clear.place(x=470, y=125) 

bouton_fermer = Button(fenetre, text="Fermer", command=fermer_fenetre, width=10 , bg="#C2CECE")
bouton_fermer.place(x=470, y=170)

# Enregistre le temps au démarrage
start_time = time.time()  
timer_label = Label(fenetre, text="Temps écoulé: 0:00", font=("Arial", 12), bg="#E8F7F7")
timer_label.place(x=455, y=280)
update_timer()




#lancer notre fenetre
fenetre.mainloop()

