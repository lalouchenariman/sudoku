#pour cree l interface graphique en python
from tkinter import *
from tkinter import messagebox
from solver2 import solver
import time

#cree notre fenetre
fenetre = Tk()
fenetre.title("Sudoku")
fenetre.geometry("432x150") 
fenetre.resizable(height=False,width=False)
#background color 
fenetre['bg']='#E8F7F7'

def centrer_fenetre(fenetre, largeur, hauteur):
    largeur_ecran = fenetre.winfo_screenwidth()
    hauteur_ecran = fenetre.winfo_screenheight()

    x_position = (largeur_ecran - largeur) // 2
    y_position = (hauteur_ecran - hauteur) // 2

    fenetre.geometry(f"{largeur}x{hauteur}+{x_position}+{y_position}")
    
    
centrer_fenetre(fenetre, 432, 150)



solvedLabel = Label(fenetre, text="Bingo!", fg="green", bg="#E8F7F7")
# Enregistre le temps au démarrage
start_time = time.time()  
timer_label = Label(fenetre, text="Temps écoulé: 0:00", font=("Arial", 12), bg="#E8F7F7")
#timer_label.grid(row=20, column=4, columnspan=3)
timer_label.place(x=230, y=120)



def update_timer():
    elapsed_time = int(time.time() - start_time)
    minutes, seconds = divmod(elapsed_time, 60)
    timer_text = f"Temps écoulé: {minutes}:{seconds:02d}"
    timer_label.config(text=timer_text)
    fenetre.after(1000, update_timer)
    
update_timer()



cells = {}

def ValidateNumber(P):
    out = (P.isdigit() or P == "") and len(P) < 2
    return out

reg = fenetre.register(ValidateNumber)

def draw2x2Grid(row, column, bgcolor):
    for i in range(2):
        for j in range(2):
            e = Entry(fenetre, width=5, bg=bgcolor, justify="center", validate="key", validatecommand=(reg, "%P"))
            e.grid(row=row + i + 1, column=column + j + 1, sticky="nsew", padx=1, pady=1, ipady=5)
            cells[(row + i + 1, column + j + 1)] = e 

def draw4x4Grid():
    color1 = "#E8F7F7"
    color2 = "#C2CECE"

    for row in range(0, 4, 2):
        for col in range(0, 4, 2):
            current_color = color1 if (row // 2 + col // 2) % 2 == 0 else color2
            draw2x2Grid( row, col, current_color)

def clearValues():
    solvedLabel.grid_remove()  
    for row in range(0, 4):
        for col in range(0, 4):
            cell = cells[(row, col)]
            cell.delete(0, "end")

def getValues():
    board = []
    solvedLabel.grid_remove() 
    for row in range(0, 4):
        rows = []
        for col in range(0, 4):
            val = cells[(row, col)].get()
            if val == "":
                rows.append(0)
            else:
                rows.append(int(val))
        board.append(rows)
    
    updateValues(board)

btnSolve = Button(fenetre, command=getValues, text="Solve", width=10,bg = "#C2CECE")
#btnSolve.grid(row=17, column=1, columnspan=5, pady=20)
btnSolve.place(x=250, y=10)

btnClear = Button(fenetre, command=clearValues, text="Clear", width=10,bg = "#C2CECE")
btnClear.place(x=250, y=45)

def updateValues(s):
    sol=solver2(s)
    if sol!="no":
        for rows in range(0,4):
            for col in range(0,4):
                cells[(rows,col)].delete(0,"end")
                cells[(rows,col)].insert(0,sol[rows-2][col-1])
        #solvedLabel.grid(row=17, column=5, pady=20) 
        solvedLabel.place(x=250, y=90)
        
    else:
        messagebox.showerror(title="Erreur", message="Il n'existe pas de solution.")
        solvedLabel.grid_remove() 

draw4x4Grid()
#lancer notre fenetre
fenetre.mainloop()

