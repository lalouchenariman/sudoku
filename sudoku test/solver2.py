N = 4  

def isSafe(sudoku, row, col, num):
    for i in range(N):
        if sudoku[row][i] == num or sudoku[i][col] == num:
            return False

    startRow = row - row % 2
    startCol = col - col % 2
    for i in range(2):
        for j in range(2):
            if sudoku[startRow + i][startCol + j] == num:
                return False
    return True

def solveSudoku(sudoku, row, col):
    if row == N - 1 and col == N:
        return True
    if col == N:
        row += 1
        col = 0

    if sudoku[row][col] > 0:
        return solveSudoku(sudoku, row, col + 1)

    for num in range(1, N + 1):
        if isSafe(sudoku, row, col, num):
            sudoku[row][col] = num
            if solveSudoku(sudoku, row, col + 1):
                return True

        sudoku[row][col] = 0
    return False

def solver(sudoku):
    if solveSudoku(sudoku, 0, 0):
        return sudoku
    else:
        return "no"

