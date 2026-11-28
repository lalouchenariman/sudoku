N = 9  
"""
	*Cette fonction vérifie si le placement du nombre num à la position spécifiée (row, col) dans la grille Sudoku sudoku est sûr en respectant les règles du Sudoku.
	*Elle examine la ligne, la colonne et le bloc 3x3 pour s'assurer que le nombre n'est pas déjà présent
"""
def isSafe(sudoku,row,col,num):
    #verifier la ligne
    for i in range(9):
        if sudoku[row][i]==num:
            return False
           
    #verifier la colonne
    for i in range(9):
        if sudoku[i][col]==num:
            return False
            
    #verifier les cases 3X3
    ligne_debut= row-row%3
    col_debut=col-col%3
    for i in range(3):
        for j in range(3):
            if sudoku[ligne_debut+i][col_debut+j]==num:
                return False
    return True
    
    
    
"""
	*Il s'agit de la fonction principale de résolution du Sudoku. Elle utilise une approche récursive pour explorer toutes les possibilités.
	*Si la position actuelle (row, col) est la dernière cellule du Sudoku, la fonction retourne True, indiquant que la solution a été trouvée.
	*Sinon, elle essaie de placer des nombres de 1 à 9 dans la cellule actuelle en respectant les règles du Sudoku.
	*Si un placement est possible, la fonction se rappelle récursivement avec la nouvelle position.
	*Si la récursion réussit, la fonction retourne True, indiquant que la solution a été trouvée
"""
def resoudre_Sudoku(sudoku,row,col):
    if row==N-1 and col==N:
        return True
    if col==N:
        row+=1
        col=0

    if sudoku[row][col]>0:
        return resoudre_Sudoku(sudoku,row,col+1)
    for num in range(1,N+1):
        if isSafe(sudoku,row,col,num):
            sudoku[row][col]=num
            if resoudre_Sudoku(sudoku,row,col+1):
                return True
        
        sudoku[row][col]=0
    return False


"""
	*Cette fonction est la fonction d'interface qui appelle solveSudoku avec les paramètres initiaux.
	*Si la résolution réussit, elle retourne la grille Sudoku résolue. Sinon, elle retourne "no".
"""
def solver(sudoku):
    if resoudre_Sudoku(sudoku,0,0):
        return sudoku
    else:
        return "no"
            


































