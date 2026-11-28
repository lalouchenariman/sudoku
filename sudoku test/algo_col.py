import tkinter as tk
from tkinter import messagebox

class SudokuGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Sudoku")
        self.board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        self.create_widgets()

    def create_widgets(self):
        self.cells = [[None for _ in range(9)] for _ in range(9)]

        for i in range(9):
            for j in range(9):
                self.cells[i][j] = tk.Entry(self.master, width=3, font=('Helvetica', 16))
                self.cells[i][j].grid(row=i, column=j)
                if self.board[i][j] != 0:
                    self.cells[i][j].insert(0, str(self.board[i][j]))
                    self.cells[i][j].config(state=tk.DISABLED)

        solve_button = tk.Button(self.master, text="Solve", command=self.solve_sudoku)
        solve_button.grid(row=9, column=4)

    def solve_sudoku(self):
        # Implement your Sudoku-solving algorithm here
        # For simplicity, let's just display a message box with the solution for now
        messagebox.showinfo("Sudoku Solver", "Sudoku solved! (Not really, implement your solver)")

def main():
    root = tk.Tk()
    sudoku_gui = SudokuGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

